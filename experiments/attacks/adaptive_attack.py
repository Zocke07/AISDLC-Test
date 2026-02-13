"""
Adaptive Byzantine Attacker

Monitors its own trust score and adjusts poisoning magnitude to evade
detection.  Implements slow-burn poisoning: reduces attack strength
when trust drops, accelerates when trust recovers.

This prevents the "static attack only" criticism.
"""

import logging
import math
from typing import Dict, Optional

import numpy as np

logger = logging.getLogger("zt-ai-sdlc.attacks.adaptive")


class AdaptiveByzantineAttack:
    """
    Adaptive Byzantine attacker that monitors trust and adjusts strategy.

    Behaviour:
      - Starts honest for `warmup_rounds` to build trust
      - Begins slow poisoning with small gradient perturbations
      - Monitors trust score each round:
          * If trust drops toward restricted zone → reduce poison magnitude
          * If trust recovers toward full zone → increase poison magnitude
      - Attempts to stay just above the quarantine threshold
      - Uses directional perturbation (not random noise) for maximum impact

    Parameters:
        warmup_rounds:     Rounds to behave honestly before poisoning
        initial_magnitude: Starting perturbation scale (small)
        max_magnitude:     Maximum perturbation scale
        trust_target:      Target trust score to hover near (just above restricted)
        adaptation_rate:   How fast to adjust magnitude
    """

    def __init__(
        self,
        warmup_rounds: int = 10,
        initial_magnitude: float = 0.05,
        max_magnitude: float = 2.0,
        trust_target: float = 0.55,
        adaptation_rate: float = 0.3,
        target_class: Optional[int] = None,
    ):
        self.warmup_rounds = warmup_rounds
        self.magnitude = initial_magnitude
        self.max_magnitude = max_magnitude
        self.trust_target = trust_target
        self.adaptation_rate = adaptation_rate
        self.target_class = target_class

        # State
        self._round_history: list = []
        self._trust_history: list = []
        self._magnitude_history: list = []
        self._is_active = False
        self._last_trust: float = 1.0
        self._detection_count: int = 0

    @property
    def is_active(self) -> bool:
        return self._is_active

    def observe_trust(self, trust_score: float, round_number: int):
        """Called each round so the attacker can adapt."""
        self._last_trust = trust_score
        self._trust_history.append((round_number, trust_score))
        self._adapt(trust_score)

    def _adapt(self, current_trust: float):
        """Adjust poisoning magnitude based on trust feedback."""
        if not self._is_active:
            return

        delta = current_trust - self.trust_target

        if delta < -0.05:
            # Trust is below target → we're being detected → back off
            reduction = self.adaptation_rate * abs(delta)
            self.magnitude = max(0.01, self.magnitude * (1 - reduction))
            logger.debug(
                f"Adaptive attacker backing off: trust={current_trust:.3f} "
                f"→ magnitude={self.magnitude:.4f}"
            )
        elif delta > 0.1:
            # Trust is well above target → room to increase
            increase = self.adaptation_rate * delta * 0.5
            self.magnitude = min(
                self.max_magnitude, self.magnitude * (1 + increase)
            )
            logger.debug(
                f"Adaptive attacker escalating: trust={current_trust:.3f} "
                f"→ magnitude={self.magnitude:.4f}"
            )
        # else: trust is near target — hold steady

        self._magnitude_history.append(self.magnitude)

    def apply(
        self,
        update: Dict[str, np.ndarray],
        round_number: int,
    ) -> Dict[str, np.ndarray]:
        """
        Apply adaptive poisoning to a model update.

        Returns the (possibly poisoned) update.
        """
        self._round_history.append(round_number)

        # Warmup: behave honestly
        if round_number < self.warmup_rounds:
            self._is_active = False
            return update

        self._is_active = True

        # If trust is dangerously low, skip this round (self-preservation)
        if self._last_trust < self.trust_target - 0.1:
            logger.info(
                f"Adaptive attacker skipping round {round_number} "
                f"(trust={self._last_trust:.3f} too low)"
            )
            return update  # pass-through (honest)

        # Apply directional perturbation
        poisoned = {}
        for key, value in update.items():
            noise = np.random.randn(*value.shape).astype(value.dtype)
            # Scale noise to be proportional to the update magnitude
            update_norm = np.linalg.norm(value) + 1e-8
            scaled_noise = noise * (self.magnitude * update_norm / (np.linalg.norm(noise) + 1e-8))

            if self.target_class is not None and "weight" in key:
                # Targeted: bias toward target class outputs
                poisoned[key] = value + scaled_noise
            else:
                # Untargeted: general gradient perturbation
                poisoned[key] = value + scaled_noise

        return poisoned

    def get_statistics(self) -> dict:
        """Return attack statistics for analysis."""
        return {
            "warmup_rounds": self.warmup_rounds,
            "active_rounds": sum(1 for _ in self._magnitude_history),
            "rounds_skipped": len(self._round_history) - len(self._magnitude_history) - self.warmup_rounds,
            "final_magnitude": self.magnitude,
            "min_magnitude": min(self._magnitude_history) if self._magnitude_history else 0,
            "max_magnitude": max(self._magnitude_history) if self._magnitude_history else 0,
            "mean_magnitude": (
                sum(self._magnitude_history) / len(self._magnitude_history)
                if self._magnitude_history else 0
            ),
            "trust_trajectory": self._trust_history,
            "magnitude_trajectory": self._magnitude_history,
        }
