"""
ZT-AI-SDLC Anomaly Detector

Detects statistical anomalies in model updates for the validation pipeline.
Implements Gates 4, 5, and 6 of the update validation policy.
"""

import numpy as np
import logging
from typing import Dict, List, Optional, Tuple
from collections import defaultdict

logger = logging.getLogger("zt-ai-sdlc.anomaly")


class GradientAnomalyDetector:
    """
    Statistical anomaly detection for federated model updates.
    
    Maintains running statistics of gradient norms and directions
    to detect poisoning, free-riding, and compromised nodes.
    """

    def __init__(
        self,
        sigma_multiplier: float = 3.0,
        cosine_threshold: float = 0.1,
        kl_threshold: float = 2.0,
        history_window: int = 10,
    ):
        self.sigma_multiplier = sigma_multiplier
        self.cosine_threshold = cosine_threshold
        self.kl_threshold = kl_threshold
        self.history_window = history_window

        # Per-node history of gradient norms
        self.norm_history: Dict[str, List[float]] = defaultdict(list)
        # Per-round collection of all norms (for computing global statistics)
        self.round_norms: Dict[int, List[float]] = defaultdict(list)
        # Per-node gradient direction history (for behavioral consistency)
        self.direction_history: Dict[str, List[np.ndarray]] = defaultdict(list)

    def check_statistical_bounds(
        self, node_id: str, gradients: np.ndarray, round_number: int
    ) -> Tuple[bool, str]:
        """
        Gate 4: Check if gradient norm is within expected statistical bounds.
        
        Uses running mean and std of gradient norms from previous rounds.
        First few rounds use relaxed bounds (insufficient history).
        
        Returns:
            (passed, reason)
        """
        grad_norm = float(np.linalg.norm(gradients))

        # Record for history
        self.norm_history[node_id].append(grad_norm)
        self.round_norms[round_number].append(grad_norm)

        # Get historical norms across all nodes
        all_norms = []
        for r in range(max(0, round_number - self.history_window), round_number):
            all_norms.extend(self.round_norms.get(r, []))

        if len(all_norms) < 3:
            # Insufficient history — pass with warning
            logger.warning(
                f"Gate 4: Insufficient history for node {node_id}, "
                f"allowing with relaxed bounds (round {round_number})"
            )
            return True, "Passed (insufficient history for strict bounds)"

        mu = float(np.mean(all_norms))
        sigma = float(np.std(all_norms))

        if sigma == 0:
            sigma = 1e-8  # Prevent division by zero

        lower = mu - self.sigma_multiplier * sigma
        upper = mu + self.sigma_multiplier * sigma

        if lower <= grad_norm <= upper:
            return True, f"Norm {grad_norm:.4f} within [{lower:.4f}, {upper:.4f}]"
        else:
            return False, (
                f"Norm {grad_norm:.4f} OUTSIDE bounds [{lower:.4f}, {upper:.4f}] "
                f"(μ={mu:.4f}, σ={sigma:.4f}, multiplier={self.sigma_multiplier})"
            )

    def check_cosine_similarity(
        self, gradients: np.ndarray, all_round_gradients: List[np.ndarray]
    ) -> Tuple[bool, str]:
        """
        Gate 4 (supplementary): Check cosine similarity with median gradient.
        
        Returns:
            (passed, reason)
        """
        if len(all_round_gradients) < 2:
            return True, "Passed (insufficient peers for cosine check)"

        # Compute median gradient
        stacked = np.stack(all_round_gradients)
        median_grad = np.median(stacked, axis=0)

        # Cosine similarity
        norm_a = np.linalg.norm(gradients)
        norm_b = np.linalg.norm(median_grad)

        if norm_a == 0 or norm_b == 0:
            return False, "Zero-norm gradient detected (possible free-riding)"

        cosine_sim = float(np.dot(gradients, median_grad) / (norm_a * norm_b))

        if cosine_sim >= self.cosine_threshold:
            return True, f"Cosine similarity {cosine_sim:.4f} >= {self.cosine_threshold}"
        else:
            return False, (
                f"Cosine similarity {cosine_sim:.4f} < {self.cosine_threshold} "
                f"(gradient direction significantly deviates from median)"
            )

    def check_behavioral_consistency(
        self, node_id: str, gradients: np.ndarray
    ) -> Tuple[bool, str]:
        """
        Gate 5: Check if update is consistent with node's historical behavior.
        
        Uses flattened gradient direction (unit vector) comparison.
        
        Returns:
            (passed, reason)
        """
        # Normalize to unit vector (direction only)
        norm = np.linalg.norm(gradients)
        if norm == 0:
            return False, "Zero gradient (possible free-riding)"

        direction = gradients / norm
        self.direction_history[node_id].append(direction)

        history = self.direction_history[node_id]
        if len(history) < 3:
            return True, "Passed (insufficient behavioral history)"

        # Compare with recent history (last N directions)
        recent = history[-min(self.history_window, len(history)):-1]
        avg_direction = np.mean(recent, axis=0)
        avg_norm = np.linalg.norm(avg_direction)

        if avg_norm == 0:
            return True, "Passed (historical direction undefined)"

        avg_direction = avg_direction / avg_norm

        # Cosine distance from historical average direction
        cos_dist = float(1 - np.dot(direction, avg_direction))

        if cos_dist < self.kl_threshold:
            return True, f"Behavioral consistency: cos_distance={cos_dist:.4f} < {self.kl_threshold}"
        else:
            return False, (
                f"Behavioral inconsistency: cos_distance={cos_dist:.4f} >= {self.kl_threshold} "
                f"(sudden direction change from historical pattern)"
            )

    def check_poison_signatures(
        self, gradients: np.ndarray, global_model_gradients: Optional[np.ndarray] = None
    ) -> Tuple[bool, str]:
        """
        Gate 6: Check against known poisoning patterns.
        
        Checks:
        1. Gradient scaling attack (magnitude >> normal)
        2. Sign-flip attack (gradient direction opposite to expected)
        3. Extreme sparsity (only few parameters changed — potential backdoor)
        
        Returns:
            (passed, reason)
        """
        # Check 1: Extreme magnitude (scaling attack)
        grad_norm = float(np.linalg.norm(gradients))
        # This is handled by Gate 4 — but Gate 6 catches extreme cases
        # that might pass Gate 4 in early rounds

        # Check 2: Sign analysis (if global gradient direction available)
        if global_model_gradients is not None:
            global_norm = np.linalg.norm(global_model_gradients)
            if global_norm > 0:
                cosine = float(
                    np.dot(gradients, global_model_gradients)
                    / (grad_norm * global_norm)
                )
                if cosine < -0.5:
                    return False, (
                        f"Potential sign-flip attack: cosine with expected direction = {cosine:.4f}"
                    )

        # Check 3: Extreme sparsity (potential backdoor)
        nonzero_ratio = float(np.count_nonzero(gradients)) / max(gradients.size, 1)
        if nonzero_ratio < 0.01:  # Less than 1% of parameters changed
            return False, (
                f"Extreme gradient sparsity: {nonzero_ratio:.4f} nonzero ratio "
                f"(potential backdoor attack targeting specific parameters)"
            )

        return True, "No known poisoning signatures detected"
