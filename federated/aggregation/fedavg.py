"""
Standard Federated Averaging (FedAvg)

McMahan et al., "Communication-Efficient Learning of Deep Networks
from Decentralized Data", AISTATS 2017.

Used as the base aggregation method in both baseline and ZT-AI-SDLC.
"""

import numpy as np
from typing import Dict, List, Optional
import logging

logger = logging.getLogger("zt-ai-sdlc.fedavg")


def federated_average(
    updates: Dict[str, np.ndarray],
    weights: Optional[Dict[str, float]] = None,
) -> np.ndarray:
    """
    Compute weighted average of model updates.
    
    Args:
        updates: Dict mapping node_id → flattened gradient/weight update
        weights: Dict mapping node_id → aggregation weight.
                 If None, uses equal weights (1/N).
    
    Returns:
        Aggregated model update (weighted average)
    """
    if not updates:
        raise ValueError("No updates to aggregate")

    node_ids = list(updates.keys())

    if weights is None:
        n = len(node_ids)
        weights = {nid: 1.0 / n for nid in node_ids}
    else:
        # Normalize weights to sum to 1
        total = sum(weights[nid] for nid in node_ids if nid in weights)
        if total == 0:
            raise ValueError("Total weight is zero — cannot aggregate")
        weights = {nid: weights.get(nid, 0) / total for nid in node_ids}

    # Weighted sum
    aggregated = np.zeros_like(list(updates.values())[0], dtype=np.float64)
    for nid in node_ids:
        w = weights.get(nid, 0)
        if w > 0:
            aggregated += w * updates[nid].astype(np.float64)

    logger.info(
        f"FedAvg: aggregated {len(updates)} updates "
        f"(weights: {', '.join(f'{nid}={weights.get(nid, 0):.3f}' for nid in node_ids)})"
    )
    return aggregated
