"""
ZT-AI-SDLC Experiment Runner

Single canonical experiment path: Docker-containerised federation
with agent-mediated Zero-Trust enforcement.

All ZT lifecycle actions are routed through the FederationService
(Identity → Policy → Validation → Aggregation agents).
No direct function invocation from this runner.

Usage (Docker — canonical):
    docker compose -f experiments/docker/docker-compose.yml up

Usage (local — structural validation only):
    python -m experiments.run_experiment --config experiments/configs/experiment_zt.yaml
"""

import argparse
import json
import os
import sys
import time
import copy
import hashlib
import logging
from datetime import datetime
from typing import Any, Dict, List, Optional

import yaml
import torch
import torch.nn as nn
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from federated.node.edge_node import EdgeNode
from federated.aggregation.fedavg import federated_average
from experiments.metrics.collector import MetricsCollector, RoundMetrics
from experiments.attacks.model_poisoning import LabelFlipAttack, GradientScalingAttack
from experiments.attacks.compromised_node import CompromisedNodeBehavior
from experiments.attacks.adaptive_attack import AdaptiveByzantineAttack

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("experiment_runner")


# ─── Model Definition ───────────────────────────────────────────

class MLPClassifier(nn.Module):
    """MLP for network traffic classification (CICIDS2017)."""

    def __init__(self, input_dim: int, hidden_dims: list,
                 output_dim: int, dropout: float = 0.2):
        super().__init__()
        layers = []
        prev = input_dim
        for h in hidden_dims:
            layers.extend([nn.Linear(prev, h), nn.ReLU(), nn.Dropout(dropout)])
            prev = h
        layers.append(nn.Linear(prev, output_dim))
        self.network = nn.Sequential(*layers)
        self.output_dim = output_dim

    def forward(self, x):
        return self.network(x)


# ─── Data Loading ────────────────────────────────────────────────

def load_dataset(config: dict) -> tuple:
    """Load and partition dataset.  Uses automated verification."""
    from datasets.download import ensure_dataset, verify_preprocessed

    dataset_name = config["dataset"]["name"]
    data_dir = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "datasets", "data"
    )

    if dataset_name == "cicids2017":
        # Automated setup — no manual step
        ready = ensure_dataset(
            raw_dir=os.path.join(os.path.dirname(data_dir), "raw"),
            output_dir=data_dir,
        )
        if ready:
            features = torch.load(
                os.path.join(data_dir, "cicids2017_features.pt"),
                weights_only=True,
            )
            labels = torch.load(
                os.path.join(data_dir, "cicids2017_labels.pt"),
                weights_only=True,
            )
        else:
            logger.warning("Dataset unavailable — using placeholder for structural validation")
            return _generate_placeholder_data(config)
    else:
        raise ValueError(f"Unknown dataset: {dataset_name}")

    # Normalise
    if config["dataset"].get("normalize", True):
        mean = features.mean(dim=0)
        std = features.std(dim=0) + 1e-8
        features = (features - mean) / std

    # Split
    n = len(features)
    n_test = int(n * config["dataset"].get("test_split", 0.1))
    n_val = int(n * config["dataset"].get("validation_split", 0.2))
    n_train = n - n_test - n_val

    indices = torch.randperm(n)
    train_idx = indices[:n_train]
    val_idx = indices[n_train:n_train + n_val]
    test_idx = indices[n_train + n_val:]

    # Dirichlet non-IID partitioning
    alpha = config["dataset"].get("dirichlet_alpha", 0.5)
    partitions = _dirichlet_partition(
        labels[train_idx], config["topology"]["num_nodes"], alpha
    )
    train_partitions = [
        (features[train_idx[p]], labels[train_idx[p]]) for p in partitions
    ]
    return train_partitions, (features[val_idx], labels[val_idx]), (features[test_idx], labels[test_idx])


def _dirichlet_partition(labels, num_partitions, alpha):
    num_classes = int(labels.max()) + 1
    class_indices = [torch.where(labels == c)[0] for c in range(num_classes)]
    parts = [[] for _ in range(num_partitions)]
    for c_idx in class_indices:
        props = np.random.dirichlet([alpha] * num_partitions)
        props /= props.sum()
        splits = (np.cumsum(props) * len(c_idx)).astype(int)
        for i, idx in enumerate(np.split(np.random.permutation(len(c_idx)), splits[:-1])):
            if len(idx) > 0:
                parts[i].extend(c_idx[idx].tolist())
    return [torch.tensor(p) for p in parts]


def _generate_placeholder_data(config):
    logger.warning("USING PLACEHOLDER DATA — NOT FOR THESIS RESULTS")
    dim_in = config["model"]["input_dim"]
    dim_out = config["model"]["output_dim"]
    n_nodes = config["topology"]["num_nodes"]
    partitions = []
    for _ in range(n_nodes):
        X = torch.randn(500, dim_in)
        y = torch.randint(0, dim_out, (500,))
        partitions.append((X, y))
    vX, vy = torch.randn(200, dim_in), torch.randint(0, dim_out, (200,))
    tX, ty = torch.randn(200, dim_in), torch.randint(0, dim_out, (200,))
    return partitions, (vX, vy), (tX, ty)


# ─── Attack Setup ────────────────────────────────────────────────

def setup_attacks(config: dict) -> Dict[int, Any]:
    attacks = {}
    for atk_cfg in config.get("attacks", []):
        idx = atk_cfg["node_index"]
        atype = atk_cfg["type"]

        if atype == "model_poisoning":
            attacks[idx] = {
                "type": "label_flip",
                "attack": LabelFlipAttack(
                    flip_ratio=atk_cfg.get("flip_ratio", 1.0),
                    target_class=atk_cfg.get("target_class", 0),
                ),
                "start_round": atk_cfg.get("start_round", 0),
                "end_round": atk_cfg.get("end_round", 999),
            }
        elif atype == "compromised_node":
            attacks[idx] = {
                "type": "compromised",
                "attack": CompromisedNodeBehavior(
                    compromise_round=atk_cfg.get("compromise_round", 25),
                    attack_type=atk_cfg.get("behavior", "gradient_scaling"),
                    scale_factor=atk_cfg.get("scale_factor", 10.0),
                ),
                "start_round": 0,
                "end_round": 999,
            }
        elif atype == "adaptive_byzantine":
            attacks[idx] = {
                "type": "adaptive",
                "attack": AdaptiveByzantineAttack(
                    warmup_rounds=atk_cfg.get("warmup_rounds", 10),
                    initial_magnitude=atk_cfg.get("initial_magnitude", 0.05),
                    max_magnitude=atk_cfg.get("max_magnitude", 2.0),
                    trust_target=atk_cfg.get("trust_target", 0.55),
                    target_class=atk_cfg.get("target_class"),
                ),
                "start_round": 0,
                "end_round": 999,
            }
    return attacks


# ─── Main Experiment Loop ────────────────────────────────────────

def run_single_experiment(config: dict, repetition: int = 0) -> dict:
    """Run one repetition of the experiment."""
    seed = config["experiment"]["seed"] + repetition
    torch.manual_seed(seed)
    np.random.seed(seed)

    zt_enabled = config.get("zero_trust", {}).get("enabled", False)
    framework = "zt-ai-sdlc" if zt_enabled else "baseline"
    logger.info(f"=== {framework} experiment (rep={repetition}, seed={seed}) ===")

    device = "cuda" if torch.cuda.is_available() else "cpu"
    logger.info(f"Device: {device}")

    # Data
    train_partitions, val_data, test_data = load_dataset(config)

    # Model
    mcfg = config["model"]
    global_model = MLPClassifier(
        mcfg["input_dim"], mcfg["hidden_dims"], mcfg["output_dim"],
        mcfg.get("dropout", 0.2),
    ).to(device)

    # Nodes
    num_nodes = config["topology"]["num_nodes"]
    local_epochs = config["topology"]["local_epochs"]
    nodes = []
    for i in range(num_nodes):
        nodes.append(EdgeNode(
            node_id=f"node-{i}",
            model=copy.deepcopy(global_model),
            train_data=train_partitions[i],
            device=device,
            learning_rate=config["training"]["learning_rate"],
            batch_size=config["training"]["batch_size"],
            local_epochs=local_epochs,
        ))

    attacks = setup_attacks(config)

    # ── ZT service boundary ──────────────────────────────────
    federation_svc = None
    if zt_enabled:
        from services.federation_service import FederationService
        zt_cfg = config["zero_trust"]
        output_dir = os.path.join(config["output"]["directory"], f"rep_{repetition}")
        federation_svc = FederationService(zt_cfg, output_dir)

        # Register all nodes
        for i in range(num_nodes):
            federation_svc.register_node(
                f"node-{i}",
                attestation={
                    "container_id": f"zt-node-{i}",
                    "image_hash": "sha256:experiment",
                    "resource_declaration": {"cpu": 1, "memory": "2G"},
                },
            )

    # Metrics
    output_dir = os.path.join(config["output"]["directory"], f"rep_{repetition}")
    collector = MetricsCollector(output_dir, config["experiment"]["name"])
    collector.start_experiment(config)

    num_rounds = config["topology"]["num_rounds"]

    # ── Federated Training Loop ──────────────────────────────
    for rnd in range(num_rounds):
        round_start = time.time()
        logger.info(f"--- Round {rnd + 1}/{num_rounds} ---")

        # Distribute global model
        gstate = global_model.state_dict()
        # Convert tensors to numpy for EdgeNode interface
        gstate_np = {k: v.cpu().numpy() for k, v in gstate.items()}
        for node in nodes:
            node.set_global_model(gstate_np)

        # Local training
        node_updates: Dict[str, dict] = {}
        for i, node in enumerate(nodes):
            nid = f"node-{i}"

            # Label-flip attack
            if i in attacks and attacks[i]["type"] == "label_flip":
                atk = attacks[i]
                if atk["start_round"] <= rnd <= atk["end_round"]:
                    _, labels = train_partitions[i]
                    node.set_train_data((train_partitions[i][0], atk["attack"].apply(labels)))

            update = node.train_local(epochs=local_epochs)

            # Compromised-node attack
            if i in attacks and attacks[i]["type"] == "compromised":
                update = attacks[i]["attack"].apply_attack(update, rnd)

            # Adaptive Byzantine attack
            if i in attacks and attacks[i]["type"] == "adaptive":
                adaptive: AdaptiveByzantineAttack = attacks[i]["attack"]
                # Feed trust observation
                if zt_enabled and federation_svc:
                    ts = federation_svc.trust_scorer.get_score(nid)
                    adaptive.observe_trust(ts, rnd)
                update = adaptive.apply(update, rnd)

            node_updates[nid] = update

        # ── Aggregation ──────────────────────────────────────
        val_start = time.time()

        if zt_enabled and federation_svc:
            # Full ZT enforcement chain via service boundary
            result = federation_svc.validate_and_aggregate(
                node_updates=node_updates,
                round_number=rnd,
                aggregation_method=config["zero_trust"].get("aggregation", {}).get("method", "trust_weighted"),
            )

            if result["aggregated"] is not None:
                # Apply aggregated update to the global model
                aggregated = result["aggregated"]
                new_state = {}
                current = global_model.state_dict()
                for key in current:
                    if key in aggregated:
                        # Convert numpy array to tensor properly
                        updated_value = current[key].cpu().numpy() + aggregated[key]
                        new_state[key] = torch.from_numpy(updated_value).float().to(device)
                    else:
                        new_state[key] = current[key]
                global_model.load_state_dict(new_state)

            accepted_set = result["accepted"]
            rejected_dict = result["rejected"]
            gate_results = result["gate_results"]
            trust_snapshot = result["trust_scores"]
            model_hash = result["model_hash"]

            validation_latency = (time.time() - val_start) * 1000

            # Detection metrics
            num_attackers = sum(
                1 for idx, atk in attacks.items()
                if (atk["type"] == "label_flip" and atk["start_round"] <= rnd)
                or (atk["type"] == "compromised" and atk["attack"].is_compromised)
                or (atk["type"] == "adaptive" and atk["attack"].is_active)
            )
            detections = sum(
                1 for nid in rejected_dict
                if int(nid.split("-")[1]) in attacks
            )
            fps = sum(
                1 for nid in rejected_dict
                if int(nid.split("-")[1]) not in attacks
            )
            detection_rate = detections / max(num_attackers, 1) if num_attackers else None
            fpr = fps / max(1, num_nodes - num_attackers)

        else:
            # Baseline: aggregate ALL updates (no validation)
            all_updates = list(node_updates.values())
            aggregated = federated_average(all_updates)
            new_state = {}
            current = global_model.state_dict()
            for key in current:
                if key in aggregated:
                    updated_value = current[key].cpu().numpy() + aggregated[key]
                    new_state[key] = torch.from_numpy(updated_value).float().to(device)
                else:
                    new_state[key] = current[key]
            global_model.load_state_dict(new_state)

            validation_latency = 0
            detection_rate = None
            fpr = None
            trust_snapshot = None
            gate_results = None
            accepted_set = set(node_updates.keys())
            model_hash = None

        # Evaluate
        global_model.eval()
        with torch.no_grad():
            tX, ty = test_data
            tX, ty = tX.to(device), ty.to(device)
            outputs = global_model(tX)
            loss = nn.CrossEntropyLoss()(outputs, ty).item()
            preds = outputs.argmax(dim=1)
            accuracy = (preds == ty).float().mean().item()
            per_class = {}
            for c in range(config["model"]["output_dim"]):
                mask = ty == c
                if mask.sum() > 0:
                    per_class[str(c)] = (preds[mask] == c).float().mean().item()

        round_lat = (time.time() - round_start) * 1000

        if model_hash is None:
            model_hash = hashlib.sha256(
                json.dumps(
                    {k: v.sum().item() for k, v in global_model.state_dict().items()},
                    sort_keys=True,
                ).encode()
            ).hexdigest()[:16]

        metrics = RoundMetrics(
            round_number=rnd,
            global_accuracy=accuracy,
            global_loss=loss,
            per_class_accuracy=per_class,
            detection_rate=detection_rate,
            false_positive_rate=fpr,
            trust_scores=trust_snapshot,
            gate_results=gate_results,
            model_hash=model_hash,
            round_latency_ms=round_lat,
            validation_latency_ms=validation_latency,
            nodes_participating=len(accepted_set),
            nodes_rejected=num_nodes - len(accepted_set),
        )
        collector.record_round(metrics)

        logger.info(
            f"  Acc: {accuracy:.4f} | Loss: {loss:.4f} | Lat: {round_lat:.0f}ms"
            + (f" | Det: {detection_rate:.2f}" if detection_rate is not None else "")
        )

    summary = collector.finish_experiment()

    # Save adaptive attack stats
    for idx, atk in attacks.items():
        if atk["type"] == "adaptive":
            stats_path = os.path.join(output_dir, f"adaptive_attack_node{idx}.json")
            with open(stats_path, "w") as f:
                json.dump(atk["attack"].get_statistics(), f, indent=2, default=str)

    logger.info(f"=== Experiment complete. Results → {output_dir} ===")
    return summary


# ─── Entry Point ─────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="ZT-AI-SDLC Experiment Runner")
    parser.add_argument("--config", required=True, help="Experiment config YAML")
    parser.add_argument("--rep", type=int, default=None, help="Single repetition index")
    parser.add_argument("--role", type=str, default=None,
                        help="Container role: aggregator | edge_node (Docker mode)")
    args = parser.parse_args()

    with open(args.config) as f:
        config = yaml.safe_load(f)

    num_reps = config.get("repetitions", 30)

    if args.rep is not None:
        run_single_experiment(config, args.rep)
    else:
        all_summaries = []
        for rep in range(num_reps):
            logger.info(f"\n{'='*60}\nREPETITION {rep+1}/{num_reps}\n{'='*60}\n")
            summary = run_single_experiment(config, rep)
            all_summaries.append(summary)

        output_base = config["output"]["directory"]
        os.makedirs(output_base, exist_ok=True)
        with open(os.path.join(output_base, "all_summaries.json"), "w") as f:
            json.dump(all_summaries, f, indent=2, default=str)
        logger.info(f"\nAll {num_reps} repetitions complete.  Results: {output_base}/")


if __name__ == "__main__":
    main()
