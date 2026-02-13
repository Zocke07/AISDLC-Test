"""
Federated Learning Experiment Runner
======================================
Drives the complete FL pipeline:
  1. Initialise global model
  2. Partition dataset across N edge nodes
  3. Run R rounds of FedAvg with network realism
  4. Record convergence, integrity, and latency metrics

This is used by the experiment scripts to produce thesis-grade results.
"""

from __future__ import annotations

import copy
import time
from typing import Dict, List, Optional, Tuple

import torch
import numpy as np
import structlog

from .models import CodeClassifier, ThreatDetector, batch_byte_tokenise
from .fed_server import FedAvgServer
from .fed_client import FedClient
from .network_simulation import NetworkSimulator, PROFILES, NetworkProfile
from .secure_aggregation import ModelSigner

logger = structlog.get_logger()


async def run_federated_experiment(
    texts: List[str],
    labels: List[int],
    num_nodes: int = 3,
    num_rounds: int = 10,
    local_epochs: int = 3,
    learning_rate: float = 1e-3,
    batch_size: int = 32,
    num_classes: int = 2,
    model_type: str = "cnn",  # "cnn" or "lstm"
    network_profiles: Optional[Dict[str, NetworkProfile]] = None,
    dropout_rate: float = 0.0,
    dp_noise_multiplier: float = 0.0,
    partition_nodes: Optional[List[str]] = None,
    seed: int = 42,
    test_texts: Optional[List[str]] = None,
    test_labels: Optional[List[int]] = None,
) -> Dict:
    """
    Run a complete federated learning experiment.

    Returns a dictionary of per-round metrics and final evaluation.
    """
    rng = np.random.RandomState(seed)
    torch.manual_seed(seed)

    # ---- 1. Create model --------------------------------------------------
    if model_type == "lstm":
        model = ThreatDetector(num_classes=num_classes)
    else:
        model = CodeClassifier(num_classes=num_classes)

    # ---- 2. Partition data across nodes -----------------------------------
    node_ids = [f"edge-node-{i+1}" for i in range(num_nodes)]
    indices = np.arange(len(texts))
    rng.shuffle(indices)
    partitions = np.array_split(indices, num_nodes)

    # ---- 3. Create clients ------------------------------------------------
    clients: Dict[str, FedClient] = {}
    node_keys: Dict[str, str] = {}
    if network_profiles is None:
        profile_names = ["regional", "wan", "metro", "satellite", "unstable"]
        network_profiles = {
            nid: PROFILES[profile_names[i % len(profile_names)]]
            for i, nid in enumerate(node_ids)
        }

    for nid in node_ids:
        c = FedClient(
            node_id=nid,
            model=model,
            learning_rate=learning_rate,
            local_epochs=local_epochs,
            batch_size=batch_size,
        )
        clients[nid] = c
        node_keys[nid] = c.public_key_hex

    # ---- 4. Create server -------------------------------------------------
    server = FedAvgServer(
        global_model=model,
        min_clients=max(1, num_nodes // 2),
        dp_noise_multiplier=dp_noise_multiplier,
        node_public_keys=node_keys,
    )

    # ---- 5. Network simulator ---------------------------------------------
    net_sim = NetworkSimulator(
        node_profiles=network_profiles,
        dropout_rate=dropout_rate,
        partition_nodes=partition_nodes,
        seed=seed,
    )

    # ---- 6. FL training loop ----------------------------------------------
    round_metrics = []

    for r in range(1, num_rounds + 1):
        round_start = time.time()

        # Select participating clients
        participants = net_sim.select_participants(node_ids)
        if len(participants) < server.min_clients:
            logger.warning("Too few participants", round=r, n=len(participants))
            round_metrics.append({
                "round": r,
                "participants": 0,
                "skipped": True,
            })
            continue

        # Distribute global model + collect updates
        updates = []
        for nid in participants:
            client = clients[nid]
            client.set_global_state(server.global_state)

            # Inject network delay (simulated)
            try:
                await net_sim.inject_delay(nid)
            except Exception:
                continue  # partitioned node

            part_idx = partitions[node_ids.index(nid)]
            part_texts = [texts[i] for i in part_idx]
            part_labels = [labels[i] for i in part_idx]

            update = client.train_local(
                texts=part_texts,
                labels=part_labels,
                round_number=r,
            )
            updates.append(update)

            # Simulate upload delay
            try:
                await net_sim.inject_delay(nid)
            except Exception:
                pass

        # Aggregate
        result = server.aggregate_round(updates)

        # Evaluate on test set
        test_acc = None
        if test_texts and test_labels:
            eval_model = copy.deepcopy(model)
            eval_model.load_state_dict(server.global_state)
            eval_model.eval()
            X_test = batch_byte_tokenise(test_texts).to("cpu")
            y_test = torch.tensor(test_labels, dtype=torch.long)
            with torch.no_grad():
                logits = eval_model(X_test)
                preds = logits.argmax(dim=1)
                test_acc = (preds == y_test).float().mean().item()

        round_elapsed = (time.time() - round_start) * 1000

        rm = {
            "round": r,
            "participants": result.num_participants,
            "rejected": result.num_rejected,
            "byzantine": result.byzantine_nodes,
            "aggregation_ms": result.aggregation_time_ms,
            "round_total_ms": round_elapsed,
            "client_metrics": result.client_metrics,
            "global_model_hash": result.global_model_hash,
        }
        if test_acc is not None:
            rm["test_accuracy"] = round(test_acc, 4)

        round_metrics.append(rm)

        logger.info(
            "FL round complete",
            round=r,
            participants=result.num_participants,
            test_acc=rm.get("test_accuracy"),
        )

    # ---- 7. Final evaluation -----------------------------------------------
    final_eval = {}
    if test_texts and test_labels:
        eval_model = copy.deepcopy(model)
        eval_model.load_state_dict(server.global_state)
        eval_model.eval()
        X_test = batch_byte_tokenise(test_texts).to("cpu")
        y_test = torch.tensor(test_labels, dtype=torch.long)
        with torch.no_grad():
            logits = eval_model(X_test)
            preds = logits.argmax(dim=1)
            final_eval["accuracy"] = round((preds == y_test).float().mean().item(), 4)
            final_eval["num_test_samples"] = len(test_labels)

    return {
        "config": {
            "num_nodes": num_nodes,
            "num_rounds": num_rounds,
            "local_epochs": local_epochs,
            "learning_rate": learning_rate,
            "dropout_rate": dropout_rate,
            "dp_noise_multiplier": dp_noise_multiplier,
            "model_type": model_type,
        },
        "rounds": round_metrics,
        "final_evaluation": final_eval,
        "network_delay_stats": net_sim.get_delay_stats(),
        "final_global_model_hash": server.global_model_hash,
    }
