"""
ZT-AI-SDLC Aggregation Server

Central federated aggregation server managing rounds, validation, and trust.
"""

import numpy as np
import torch
import torch.nn as nn
import hashlib
import json
import logging
from typing import Dict, List, Optional, Tuple
from datetime import datetime
from pathlib import Path

logger = logging.getLogger("zt-ai-sdlc.server")


class AggregationServer:
    """
    Central aggregation server for ZT-AI-SDLC federated learning.
    
    Orchestrates:
    1. Round management (initiate, collect, aggregate, validate)
    2. Validation pipeline invocation
    3. Trust score updates
    4. Model signing and storage
    """

    def __init__(
        self,
        global_model: nn.Module,
        aggregation_method: str = "trust_weighted",
        num_rounds: int = 50,
        min_nodes_per_round: int = 3,
        device: str = "cuda" if torch.cuda.is_available() else "cpu",
        results_dir: str = "results",
    ):
        self.global_model = global_model.to(device)
        self.aggregation_method = aggregation_method
        self.num_rounds = num_rounds
        self.min_nodes_per_round = min_nodes_per_round
        self.device = device
        self.results_dir = Path(results_dir)
        self.results_dir.mkdir(parents=True, exist_ok=True)

        self.current_round = 0
        self.round_history: List[dict] = []
        self.registered_nodes: Dict[str, dict] = {}

    def get_global_params(self) -> Dict[str, np.ndarray]:
        """Get current global model parameters."""
        return {
            k: v.detach().cpu().numpy()
            for k, v in self.global_model.state_dict().items()
        }

    def register_node(self, node_id: str, node_info: dict):
        """Register an edge node."""
        self.registered_nodes[node_id] = {
            **node_info,
            "certificate_valid": True,
            "registered_at": datetime.utcnow().isoformat(),
        }
        logger.info(f"Registered node: {node_id}")

    def aggregate_round(
        self,
        verified_updates: Dict[str, np.ndarray],
        trust_scores: Dict[str, float],
    ) -> np.ndarray:
        """
        Aggregate verified updates using configured method.
        
        Args:
            verified_updates: Node ID → flattened update (only verified updates)
            trust_scores: Node ID → current trust score
            
        Returns:
            Aggregated update
        """
        if self.aggregation_method == "trust_weighted":
            from federated.aggregation.trust_weighted import trust_weighted_aggregate
            return trust_weighted_aggregate(verified_updates, trust_scores)
        elif self.aggregation_method == "krum":
            from federated.aggregation.krum import krum_aggregate
            return krum_aggregate(verified_updates)
        elif self.aggregation_method == "trimmed_mean":
            from federated.aggregation.trimmed_mean import trimmed_mean_aggregate
            return trimmed_mean_aggregate(verified_updates)
        else:
            from federated.aggregation.fedavg import federated_average
            return federated_average(verified_updates)

    def apply_update(self, aggregated_update: np.ndarray, template_params: Dict[str, np.ndarray]):
        """Apply aggregated update to global model."""
        current_params = self.get_global_params()
        new_params = {}
        offset = 0
        for k, v in template_params.items():
            size = v.size
            update_slice = aggregated_update[offset: offset + size].reshape(v.shape)
            new_params[k] = current_params[k] + update_slice
            offset += size

        state_dict = {
            k: torch.tensor(v, dtype=torch.float32).to(self.device)
            for k, v in new_params.items()
        }
        self.global_model.load_state_dict(state_dict)

    def save_round_metrics(self, round_number: int, metrics: dict):
        """Save metrics for a training round."""
        metrics["round"] = round_number
        metrics["timestamp"] = datetime.utcnow().isoformat()
        self.round_history.append(metrics)

        # Save to disk
        metrics_file = self.results_dir / "round_metrics.jsonl"
        with open(metrics_file, "a") as f:
            f.write(json.dumps(metrics) + "\n")

    def save_global_model(self, round_number: int):
        """Save global model checkpoint."""
        checkpoint_dir = self.results_dir / "checkpoints"
        checkpoint_dir.mkdir(exist_ok=True)
        torch.save(
            self.global_model.state_dict(),
            checkpoint_dir / f"global_model_round_{round_number}.pt",
        )
