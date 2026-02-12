"""
Baseline FedAvg Server — No Zero-Trust Controls.

This is the controlled comparison against ZT-AI-SDLC.
Accepts ALL updates without validation, identity checks, or trust scoring.
"""

import copy
import logging
from typing import Dict, List, Optional

import torch

logger = logging.getLogger("baseline_server")


class BaselineAggregationServer:
    """
    Standard FedAvg aggregation server.
    No trust engine, no validation pipeline, no identity verification.
    """
    
    def __init__(self, global_model: torch.nn.Module):
        self.global_model = global_model
        self.round_number = 0
        self.registered_nodes: List[str] = []
    
    def register_node(self, node_id: str):
        """Register a node (no identity verification)."""
        self.registered_nodes.append(node_id)
        logger.info(f"Registered node: {node_id}")
    
    def get_global_model(self) -> dict:
        """Distribute current global model."""
        return copy.deepcopy(self.global_model.state_dict())
    
    def aggregate_round(
        self,
        updates: Dict[str, Dict[str, torch.Tensor]],
        weights: Optional[Dict[str, float]] = None
    ) -> dict:
        """
        Aggregate all submitted updates using FedAvg.
        
        CRITICAL DIFFERENCE from ZT-AI-SDLC:
        - NO identity verification (Gate 1 absent)
        - NO freshness check (Gate 2 absent)
        - NO signature verification (Gate 3 absent)
        - NO statistical bounds check (Gate 4 absent)
        - NO behavioral consistency check (Gate 5 absent)
        - NO poison detection (Gate 6 absent)
        - NO trust scoring
        - ALL updates accepted regardless of content
        """
        if not updates:
            logger.warning("No updates received this round")
            return self.global_model.state_dict()
        
        update_list = list(updates.values())
        
        if weights:
            weight_list = [weights.get(nid, 1.0) for nid in updates.keys()]
            total = sum(weight_list)
            weight_list = [w / total for w in weight_list]
        else:
            weight_list = [1.0 / len(update_list)] * len(update_list)
        
        # Simple weighted average
        aggregated = {}
        for key in update_list[0].keys():
            aggregated[key] = sum(
                w * u[key] for w, u in zip(weight_list, update_list)
            )
        
        self.global_model.load_state_dict(aggregated)
        self.round_number += 1
        
        logger.info(
            f"Round {self.round_number}: aggregated {len(updates)} updates "
            f"(all accepted, no validation)"
        )
        
        return aggregated
