"""
Coordinate-wise Trimmed Mean Aggregation

Yin et al., "Byzantine-Robust Distributed Learning: Towards Optimal
Statistical Rates", ICML 2018.

Trims extreme values coordinate-wise before averaging.
"""

import numpy as np
from typing import Dict
import logging

logger = logging.getLogger("zt-ai-sdlc.trimmed_mean")


def trimmed_mean_aggregate(
    updates: Dict[str, np.ndarray],
    trim_ratio: float = 0.1,
) -> np.ndarray:
    """
    Coordinate-wise trimmed mean aggregation.
    
    For each coordinate (parameter), removes the top and bottom
    trim_ratio fraction of values, then averages the remaining.
    
    Args:
        updates: Dict mapping node_id → flattened gradient update
        trim_ratio: Fraction to trim from each end (0.1 = trim top/bottom 10%)
        
    Returns:
        Aggregated model update
    """
    if not updates:
        raise ValueError("No updates to aggregate")

    vectors = np.array(list(updates.values()))  # Shape: (n_nodes, n_params)
    n = vectors.shape[0]

    trim_count = max(1, int(n * trim_ratio))

    if 2 * trim_count >= n:
        logger.warning(
            f"Trim count {trim_count}*2 >= n={n}, reducing to trim 1 from each end"
        )
        trim_count = max(1, n // 2 - 1)

    # Sort along node axis for each parameter
    sorted_vectors = np.sort(vectors, axis=0)

    # Trim top and bottom
    trimmed = sorted_vectors[trim_count: n - trim_count]

    # Average remaining
    aggregated = np.mean(trimmed, axis=0).astype(np.float64)

    logger.info(
        f"Trimmed Mean: aggregated {n} updates, trimmed {trim_count} from each end"
    )
    return aggregated
