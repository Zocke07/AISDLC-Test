"""
Byzantine-tolerant Krum Aggregation

Blanchard et al., "Machine Learning with Adversaries: Byzantine Tolerant
Gradient Descent", NeurIPS 2017.

Selects the update closest to its neighbors, excluding outliers.
Tolerates up to f < n/3 Byzantine (adversarial) nodes.
"""

import numpy as np
from typing import Dict, Optional
import logging

logger = logging.getLogger("zt-ai-sdlc.krum")


def krum_select(
    updates: Dict[str, np.ndarray],
    num_byzantine: int = 1,
    multi_krum_k: int = 1,
) -> Dict[str, np.ndarray]:
    """
    Multi-Krum Byzantine-tolerant selection.
    
    Selects k updates (closest to their neighbors) from n updates,
    tolerating up to f Byzantine nodes.
    
    Requirement: n >= 2f + 3
    
    Args:
        updates: Dict mapping node_id → flattened gradient update
        num_byzantine: Expected number of Byzantine nodes (f)
        multi_krum_k: Number of updates to select (k). 
                      k=1 is standard Krum, k>1 is Multi-Krum.
    
    Returns:
        Dict of selected node_id → update (subset of input)
    """
    n = len(updates)
    f = num_byzantine

    if n < 2 * f + 3:
        logger.warning(
            f"Krum requires n >= 2f+3, but n={n}, f={f}. "
            f"Falling back to full selection (no Byzantine tolerance)."
        )
        return dict(updates)

    node_ids = list(updates.keys())
    vectors = np.array([updates[nid] for nid in node_ids])

    # Compute pairwise distances
    scores = np.zeros(n)
    for i in range(n):
        distances = np.array([
            np.linalg.norm(vectors[i] - vectors[j]) ** 2
            for j in range(n) if j != i
        ])
        # Sum of n - f - 2 closest distances
        distances.sort()
        scores[i] = np.sum(distances[: n - f - 2])

    # Select k nodes with lowest scores (closest to neighbors)
    selected_indices = np.argsort(scores)[:multi_krum_k]
    selected = {node_ids[i]: updates[node_ids[i]] for i in selected_indices}

    logger.info(
        f"Krum: selected {multi_krum_k}/{n} updates "
        f"(f={f}, selected nodes: {[node_ids[i] for i in selected_indices]})"
    )
    return selected


def krum_aggregate(
    updates: Dict[str, np.ndarray],
    num_byzantine: int = 1,
    multi_krum_k: int = 1,
) -> np.ndarray:
    """
    Krum-based aggregation: select + average selected updates.
    
    Returns:
        Aggregated model update
    """
    selected = krum_select(updates, num_byzantine, multi_krum_k)
    
    # Average selected updates
    aggregated = np.mean(
        list(selected.values()), axis=0
    ).astype(np.float64)
    
    return aggregated
