"""
ZT-AI-SDLC Experiment Runner.

Orchestrates a complete federated learning experiment with or without
Zero-Trust controls. Designed for single-machine Docker simulation
on NVIDIA RTX 4000 Ada (20GB VRAM).

Usage:
    # Run ZT experiment
    python -m experiments.run_experiment --config experiments/configs/experiment_zt.yaml

    # Run baseline experiment
    python -m experiments.run_experiment --config experiments/configs/experiment_baseline.yaml

    # Run single repetition
    python -m experiments.run_experiment --config experiments/configs/experiment_zt.yaml --rep 1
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
from typing import Dict, List, Optional, Any

import yaml
import torch
import torch.nn as nn
import numpy as np

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from federated.node.edge_node import EdgeNode
from federated.aggregation.fedavg import federated_average
from federated.aggregation.krum import krum_aggregate
from federated.aggregation.trimmed_mean import trimmed_mean_aggregate
from federated.aggregation.trust_weighted import trust_weighted_aggregate
from federated.validation.validation_pipeline import ValidationPipeline
from trust_engine.trust_scorer import TrustScorer
from trust_engine.anomaly_detector import GradientAnomalyDetector
from identity.certificate_authority import CertificateAuthority
from identity.agent_auth import AgentAuthenticator
from identity.artifact_signer import ArtifactSigner
from experiments.metrics.collector import MetricsCollector, RoundMetrics
from experiments.attacks.model_poisoning import LabelFlipAttack, GradientScalingAttack
from experiments.attacks.compromised_node import CompromisedNodeBehavior

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("experiment_runner")


# ─── Model Definition ───

class MLPClassifier(nn.Module):
    """Simple MLP for network traffic classification (CICIDS2017)."""
    
    def __init__(self, input_dim: int, hidden_dims: list, output_dim: int,
                 dropout: float = 0.2):
        super().__init__()
        layers = []
        prev_dim = input_dim
        for h_dim in hidden_dims:
            layers.extend([
                nn.Linear(prev_dim, h_dim),
                nn.ReLU(),
                nn.Dropout(dropout)
            ])
            prev_dim = h_dim
        layers.append(nn.Linear(prev_dim, output_dim))
        self.network = nn.Sequential(*layers)
        self.output_dim = output_dim
    
    def forward(self, x):
        return self.network(x)


# ─── Data Loading ───

def load_dataset(config: dict) -> tuple:
    """
    Load and partition dataset according to config.
    Returns (train_partitions, val_data, test_data).
    """
    dataset_name = config["dataset"]["name"]
    num_nodes = config["topology"]["num_nodes"]
    
    data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets", "data")
    
    if dataset_name == "cicids2017":
        features_path = os.path.join(data_dir, "cicids2017_features.pt")
        labels_path = os.path.join(data_dir, "cicids2017_labels.pt")
        
        if not os.path.exists(features_path):
            logger.warning(
                f"Dataset not found at {features_path}. "
                "Run 'python -m datasets.download' first. "
                "Using synthetic placeholder for structural validation."
            )
            return _generate_placeholder_data(config)
        
        features = torch.load(features_path)
        labels = torch.load(labels_path)
    else:
        raise ValueError(f"Unknown dataset: {dataset_name}")
    
    # Normalize
    if config["dataset"].get("normalize", True):
        mean = features.mean(dim=0)
        std = features.std(dim=0) + 1e-8
        features = (features - mean) / std
    
    # Split: train / val / test
    n = len(features)
    val_split = config["dataset"].get("validation_split", 0.2)
    test_split = config["dataset"].get("test_split", 0.1)
    
    n_test = int(n * test_split)
    n_val = int(n * val_split)
    n_train = n - n_test - n_val
    
    indices = torch.randperm(n)
    train_idx = indices[:n_train]
    val_idx = indices[n_train:n_train + n_val]
    test_idx = indices[n_train + n_val:]
    
    # Partition training data via Dirichlet for non-IID
    alpha = config["dataset"].get("dirichlet_alpha", 0.5)
    partitions = _dirichlet_partition(
        labels[train_idx], num_nodes, alpha
    )
    
    train_partitions = []
    for part_indices in partitions:
        actual_indices = train_idx[part_indices]
        train_partitions.append((features[actual_indices], labels[actual_indices]))
    
    val_data = (features[val_idx], labels[val_idx])
    test_data = (features[test_idx], labels[test_idx])
    
    return train_partitions, val_data, test_data


def _dirichlet_partition(
    labels: torch.Tensor, num_partitions: int, alpha: float
) -> list:
    """Partition data indices using Dirichlet distribution for non-IID split."""
    num_classes = int(labels.max()) + 1
    class_indices = [
        torch.where(labels == c)[0] for c in range(num_classes)
    ]
    
    partitions = [[] for _ in range(num_partitions)]
    
    for c_indices in class_indices:
        # Dirichlet distribution for this class
        proportions = np.random.dirichlet([alpha] * num_partitions)
        proportions = proportions / proportions.sum()
        
        # Split class indices according to proportions
        split_points = (np.cumsum(proportions) * len(c_indices)).astype(int)
        split_indices = np.split(
            np.random.permutation(len(c_indices)),
            split_points[:-1]
        )
        
        for i, idx in enumerate(split_indices):
            if len(idx) > 0:
                partitions[i].extend(c_indices[idx].tolist())
    
    return [torch.tensor(p) for p in partitions]


def _generate_placeholder_data(config: dict) -> tuple:
    """Generate placeholder data for structural validation only."""
    logger.warning("USING PLACEHOLDER DATA — NOT FOR THESIS RESULTS")
    input_dim = config["model"]["input_dim"]
    output_dim = config["model"]["output_dim"]
    num_nodes = config["topology"]["num_nodes"]
    samples_per_node = 500
    
    partitions = []
    for _ in range(num_nodes):
        X = torch.randn(samples_per_node, input_dim)
        y = torch.randint(0, output_dim, (samples_per_node,))
        partitions.append((X, y))
    
    val_X = torch.randn(200, input_dim)
    val_y = torch.randint(0, output_dim, (200,))
    test_X = torch.randn(200, input_dim)
    test_y = torch.randint(0, output_dim, (200,))
    
    return partitions, (val_X, val_y), (test_X, test_y)


# ─── Attack Setup ───

def setup_attacks(config: dict) -> Dict[int, Any]:
    """Configure attack objects per node based on experiment config."""
    attacks = {}
    for attack_cfg in config.get("attacks", []):
        node_idx = attack_cfg["node_index"]
        atype = attack_cfg["type"]
        
        if atype == "model_poisoning":
            attacks[node_idx] = {
                "type": "label_flip",
                "attack": LabelFlipAttack(
                    flip_ratio=attack_cfg.get("flip_ratio", 1.0),
                    target_class=attack_cfg.get("target_class", 0)
                ),
                "start_round": attack_cfg.get("start_round", 0),
                "end_round": attack_cfg.get("end_round", 999)
            }
        elif atype == "compromised_node":
            attacks[node_idx] = {
                "type": "compromised",
                "attack": CompromisedNodeBehavior(
                    compromise_round=attack_cfg.get("compromise_round", 25),
                    attack_type=attack_cfg.get("behavior", "gradient_scaling"),
                    scale_factor=attack_cfg.get("scale_factor", 10.0)
                ),
                "start_round": 0,
                "end_round": 999
            }
    
    return attacks


# ─── Main Experiment Loop ───

def run_single_experiment(config: dict, repetition: int = 0) -> dict:
    """Run a single experiment (one repetition)."""
    seed = config["experiment"]["seed"] + repetition
    torch.manual_seed(seed)
    np.random.seed(seed)
    
    zt_enabled = config.get("zero_trust", {}).get("enabled", False)
    framework = "zt-ai-sdlc" if zt_enabled else "baseline"
    
    logger.info(f"=== Starting {framework} experiment (rep={repetition}, seed={seed}) ===")
    
    # Device
    device = "cuda" if torch.cuda.is_available() else "cpu"
    logger.info(f"Device: {device}")
    if device == "cuda":
        logger.info(f"GPU: {torch.cuda.get_device_name(0)}")
    
    # Load data
    train_partitions, val_data, test_data = load_dataset(config)
    
    # Initialize model
    model_cfg = config["model"]
    global_model = MLPClassifier(
        input_dim=model_cfg["input_dim"],
        hidden_dims=model_cfg["hidden_dims"],
        output_dim=model_cfg["output_dim"],
        dropout=model_cfg.get("dropout", 0.2)
    ).to(device)
    
    # Initialize edge nodes
    num_nodes = config["topology"]["num_nodes"]
    nodes = []
    for i in range(num_nodes):
        node = EdgeNode(
            node_id=f"node-{i}",
            model=copy.deepcopy(global_model),
            train_data=train_partitions[i],
            device=device,
            learning_rate=config["training"]["learning_rate"],
            batch_size=config["training"]["batch_size"]
        )
        nodes.append(node)
    
    # Setup attacks
    attacks = setup_attacks(config)
    
    # Initialize ZT components (if enabled)
    trust_scorer = None
    anomaly_detector = None
    validation_pipeline = None
    ca = None
    agent_auth = None
    artifact_signer = None
    
    if zt_enabled:
        zt_cfg = config["zero_trust"]
        
        trust_scorer = TrustScorer(
            alpha=zt_cfg["trust"]["alpha"],
            initial_trust=zt_cfg["trust"]["initial_node_trust"],
            full_threshold=zt_cfg["trust"]["full_threshold"],
            restricted_threshold=zt_cfg["trust"]["restricted_threshold"]
        )
        
        anomaly_detector = GradientAnomalyDetector(
            sigma_multiplier=zt_cfg["validation"]["gate_4_statistical"]["sigma_multiplier"],
            cosine_threshold=zt_cfg["validation"]["gate_4_statistical"]["cosine_threshold"],
            kl_threshold=zt_cfg["validation"]["gate_5_consistency"]["kl_threshold"]
        )
        
        validation_pipeline = ValidationPipeline(
            anomaly_detector=anomaly_detector,
            trust_scorer=trust_scorer
        )
        
        ca = CertificateAuthority()
        agent_auth = AgentAuthenticator()
        artifact_signer = ArtifactSigner()
        
        # Register nodes with CA
        for i, node in enumerate(nodes):
            ca.issue_certificate(
                node_id=f"node-{i}",
                attestation_data={"hardware": "docker-sim", "index": i}
            )
        
        # Initialize trust for all nodes
        for i in range(num_nodes):
            trust_scorer.initialize_node(f"node-{i}")
    
    # Metrics collector
    output_dir = os.path.join(
        config["output"]["directory"],
        f"rep_{repetition}"
    )
    collector = MetricsCollector(output_dir, config["experiment"]["name"])
    collector.start_experiment(config)
    
    num_rounds = config["topology"]["num_rounds"]
    local_epochs = config["topology"]["local_epochs"]
    
    # ─── Federated Training Loop ───
    for round_num in range(num_rounds):
        round_start = time.time()
        logger.info(f"--- Round {round_num + 1}/{num_rounds} ---")
        
        # Distribute global model to nodes
        global_state = global_model.state_dict()
        for node in nodes:
            node.set_global_model(global_state)
        
        # Local training at each node
        node_updates = {}
        for i, node in enumerate(nodes):
            node_id = f"node-{i}"
            
            # Apply label flip attack if configured
            if i in attacks and attacks[i]["type"] == "label_flip":
                atk = attacks[i]
                if atk["start_round"] <= round_num <= atk["end_round"]:
                    _, labels = train_partitions[i]
                    flipped_labels = atk["attack"].apply(labels)
                    node.train_data = (train_partitions[i][0], flipped_labels)
                    logger.info(f"  [ATTACK] Node {i}: label flip active")
            
            # Train locally
            update = node.train_local(epochs=local_epochs)
            
            # Apply compromised node attack if configured
            if i in attacks and attacks[i]["type"] == "compromised":
                update = attacks[i]["attack"].apply_attack(update, round_num)
                if attacks[i]["attack"].is_compromised:
                    logger.info(f"  [ATTACK] Node {i}: compromised (gradient scaling)")
            
            node_updates[node_id] = update
        
        # ─── Aggregation (with or without ZT) ───
        validation_start = time.time()
        
        if zt_enabled:
            # Run validation pipeline on each update
            accepted_updates = {}
            round_detections = 0
            round_fps = 0
            gate_results = {}
            
            for node_id, update in node_updates.items():
                result = validation_pipeline.validate(
                    node_id=node_id,
                    update=update,
                    round_number=round_num
                )
                
                # Log gate results
                for gr in result.gate_results:
                    gate_name = gr.gate_name
                    gate_results.setdefault(gate_name, {"pass": 0, "fail": 0})
                    if gr.passed:
                        gate_results[gate_name]["pass"] += 1
                    else:
                        gate_results[gate_name]["fail"] += 1
                    
                    collector.record_gate_result(
                        round_num, node_id, gate_name, gr.passed,
                        {"message": gr.message}
                    )
                
                if result.accepted:
                    accepted_updates[node_id] = update
                    # Update trust positively
                    trust_scorer.update(node_id, verification_score=1.0)
                else:
                    # Update trust negatively
                    trust_scorer.update(node_id, verification_score=0.0)
                    logger.info(f"  [ZT] Rejected update from {node_id}: {result.rejection_reason}")
                    
                    # Track detection accuracy
                    node_idx = int(node_id.split("-")[1])
                    if node_idx in attacks:
                        round_detections += 1  # True positive
                    else:
                        round_fps += 1  # False positive
            
            # Trust-weighted aggregation of accepted updates
            if accepted_updates:
                trust_weights = {
                    nid: trust_scorer.get_trust(nid)
                    for nid in accepted_updates
                }
                
                agg_method = config["zero_trust"]["aggregation"]["method"]
                if agg_method == "trust_weighted":
                    aggregated = trust_weighted_aggregate(
                        list(accepted_updates.values()),
                        list(trust_weights.values()),
                        node_ids=list(accepted_updates.keys())
                    )
                elif agg_method == "krum":
                    aggregated = krum_aggregate(list(accepted_updates.values()))
                else:
                    aggregated = federated_average(list(accepted_updates.values()))
                
                global_model.load_state_dict(aggregated)
            
            validation_latency = (time.time() - validation_start) * 1000
            
            # Compute detection metrics
            num_active_attackers = sum(
                1 for idx, atk in attacks.items()
                if (atk["type"] == "label_flip" and atk["start_round"] <= round_num)
                or (atk["type"] == "compromised" and atk["attack"].is_compromised)
            )
            detection_rate = (
                round_detections / num_active_attackers
                if num_active_attackers > 0 else None
            )
            fpr = round_fps / max(1, num_nodes - num_active_attackers)
            
            trust_scores_snapshot = {
                f"node-{i}": trust_scorer.get_trust(f"node-{i}")
                for i in range(num_nodes)
            }
        else:
            # Baseline: aggregate all updates without validation
            aggregated = federated_average(list(node_updates.values()))
            global_model.load_state_dict(aggregated)
            
            validation_latency = 0
            detection_rate = None
            fpr = None
            trust_scores_snapshot = None
            gate_results = None
        
        # Evaluate global model
        global_model.eval()
        with torch.no_grad():
            test_X, test_y = test_data
            test_X, test_y = test_X.to(device), test_y.to(device)
            outputs = global_model(test_X)
            loss = nn.CrossEntropyLoss()(outputs, test_y).item()
            preds = outputs.argmax(dim=1)
            accuracy = (preds == test_y).float().mean().item()
            
            # Per-class accuracy
            num_classes = config["model"]["output_dim"]
            per_class_acc = {}
            for c in range(num_classes):
                mask = test_y == c
                if mask.sum() > 0:
                    per_class_acc[str(c)] = (preds[mask] == c).float().mean().item()
        
        round_latency = (time.time() - round_start) * 1000
        
        # Model hash for integrity tracking
        model_hash = hashlib.sha256(
            json.dumps({k: v.sum().item() for k, v in global_model.state_dict().items()},
                       sort_keys=True).encode()
        ).hexdigest()[:16]
        
        # Record metrics
        metrics = RoundMetrics(
            round_number=round_num,
            global_accuracy=accuracy,
            global_loss=loss,
            per_class_accuracy=per_class_acc,
            detection_rate=detection_rate,
            false_positive_rate=fpr,
            trust_scores=trust_scores_snapshot,
            gate_results=gate_results,
            model_hash=model_hash,
            round_latency_ms=round_latency,
            validation_latency_ms=validation_latency,
            nodes_participating=len(accepted_updates) if zt_enabled else num_nodes,
            nodes_rejected=(num_nodes - len(accepted_updates)) if zt_enabled else 0,
        )
        collector.record_round(metrics)
        
        logger.info(
            f"  Accuracy: {accuracy:.4f} | Loss: {loss:.4f} | "
            f"Latency: {round_latency:.0f}ms"
            + (f" | Detection: {detection_rate:.2f}" if detection_rate is not None else "")
        )
    
    # Finalize
    summary = collector.finish_experiment()
    logger.info(f"=== Experiment complete. Results saved to {output_dir} ===")
    
    return summary


def main():
    parser = argparse.ArgumentParser(description="ZT-AI-SDLC Experiment Runner")
    parser.add_argument(
        "--config", required=True,
        help="Path to experiment configuration YAML"
    )
    parser.add_argument(
        "--rep", type=int, default=None,
        help="Run a single repetition (0-indexed). If not set, runs all."
    )
    parser.add_argument(
        "--role", type=str, default=None,
        help="Container role: aggregator or edge_node (for Docker mode)"
    )
    args = parser.parse_args()
    
    # Load config
    with open(args.config) as f:
        config = yaml.safe_load(f)
    
    num_reps = config.get("repetitions", 1)
    
    if args.rep is not None:
        # Single repetition
        run_single_experiment(config, args.rep)
    else:
        # All repetitions
        all_summaries = []
        for rep in range(num_reps):
            logger.info(f"\n{'=' * 60}")
            logger.info(f"REPETITION {rep + 1}/{num_reps}")
            logger.info(f"{'=' * 60}\n")
            summary = run_single_experiment(config, rep)
            all_summaries.append(summary)
        
        # Save aggregate results
        output_base = config["output"]["directory"]
        with open(os.path.join(output_base, "all_summaries.json"), "w") as f:
            json.dump(all_summaries, f, indent=2, default=str)
        
        logger.info(f"\nAll {num_reps} repetitions complete.")
        logger.info(f"Results: {output_base}/")


if __name__ == "__main__":
    main()
