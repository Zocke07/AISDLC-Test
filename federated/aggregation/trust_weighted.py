"""
ZT-AI-SDLC Trust-Weighted Aggregation

Zero-Trust specific aggregation that weights updates by node trust scores.
Combines trust weighting with optional Byzantine-tolerant selection.
"""

import numpy as np
from typing import Dict, Optional
import logging

logger = logging.getLogger("zt-ai-sdlc.trust_weighted")


def trust_weighted_aggregate(
    updates: Dict[str, np.ndarray],
    trust_scores: Dict[str, float],
    quarantine_threshold: float = 0.5,
    use_krum_prefilter: bool = True,
    krum_byzantine_estimate: int = 1,
) -> np.ndarray:
    """
    Trust-score-weighted federated aggregation.
    
    This is the core ZT-AI-SDLC aggregation method:
    1. Exclude quarantined nodes (trust < threshold)
    2. Optionally pre-filter with Krum (Byzantine tolerance)
    3. Weight remaining updates proportionally to trust scores
    4. Compute weighted average
    
    Args:
        updates: Dict mapping node_id → flattened gradient update
        trust_scores: Dict mapping node_id → current trust score [0, 1]
        quarantine_threshold: Nodes below this trust are excluded
        use_krum_prefilter: Whether to apply Krum before trust-weighting
        krum_byzantine_estimate: Expected byzantine count for Krum
        
    Returns:
        Trust-weighted aggregated model update
    """
    # Step 1: Exclude quarantined nodes
    active_updates = {}
    excluded = []
    for nid, update in updates.items():
        score = trust_scores.get(nid, 0.0)
        if score >= quarantine_threshold:
            active_updates[nid] = update
        else:
            excluded.append(nid)

    if excluded:
        logger.info(f"Excluded quarantined nodes: {excluded}")

    if not active_updates:
        raise ValueError("All nodes quarantined — cannot aggregate")

    # Step 2: Optional Krum pre-filter
    if use_krum_prefilter and len(active_updates) >= 2 * krum_byzantine_estimate + 3:
        from federated.aggregation.krum import krum_select
        # Select top k = n - f updates (Multi-Krum)
        k = len(active_updates) - krum_byzantine_estimate
        active_updates = krum_select(
            active_updates, krum_byzantine_estimate, multi_krum_k=k
        )
        logger.info(f"Krum pre-filter: {k}/{len(updates)} updates selected")

    # Step 3: Compute trust-proportional weights
    active_scores = {
        nid: trust_scores.get(nid, 0.0) for nid in active_updates
    }
    total_score = sum(active_scores.values())

    if total_score == 0:
        # Equal weights if all scores are zero (shouldn't happen if threshold > 0)
        n = len(active_updates)
        weights = {nid: 1.0 / n for nid in active_updates}
    else:
        weights = {nid: score / total_score for nid, score in active_scores.items()}

    # Step 4: Weighted average
    aggregated = np.zeros_like(list(active_updates.values())[0], dtype=np.float64)
    for nid, update in active_updates.items():
        aggregated += weights[nid] * update.astype(np.float64)

    logger.info(
        f"Trust-weighted aggregation: {len(active_updates)} nodes, "
        f"weights: {', '.join(f'{nid}={weights[nid]:.3f}' for nid in active_updates)}"
    )
    return aggregated
