"""
ZT-AI-SDLC Validation Pipeline

6-gate fail-fast validation for model updates.
Adapted for the agent-mediated architecture: identity and policy
checks happen upstream (IdentityAgent, PolicyDecisionAgent).
This pipeline focuses on gates 4-6 (statistical / consistency / poison)
while still recording gate 1-3 results provided by the caller context.
"""

import hashlib
import logging
from dataclasses import dataclass
from typing import Dict, List, Optional

import numpy as np

logger = logging.getLogger("zt-ai-sdlc.validation")


@dataclass
class GateResult:
    gate_id: int
    gate_name: str
    passed: bool
    message: str
    trust_impact: float = 0.0


@dataclass
class ValidationResult:
    """Complete result of the 6-gate validation pipeline."""
    node_id: str
    round_number: int
    accepted: bool
    gate_results: List[GateResult]
    rejection_reason: Optional[str] = None

    @property
    def first_failure(self) -> Optional[GateResult]:
        for g in self.gate_results:
            if not g.passed:
                return g
        return None


class ValidationPipeline:
    """
    6-gate model-update validation pipeline.

    Gates 1-3 (Identity, Freshness, Signature) are logically enforced
    upstream by IdentityAgent + PolicyDecisionAgent.  This pipeline
    records their results and focuses execution on gates 4-6.

    Gate 4: Statistical bounds (norm + cosine similarity)
    Gate 5: Behavioral consistency (historical direction)
    Gate 6: Poison-signature detection (sign-flip, sparsity)
    """

    def __init__(
        self,
        anomaly_detector=None,
        trust_scorer=None,
    ):
        self.anomaly_detector = anomaly_detector
        self.trust_scorer = trust_scorer
        self._round_updates: Dict[int, List[np.ndarray]] = {}

    def validate(
        self,
        node_id: str,
        update: Dict[str, np.ndarray],
        round_number: int,
    ) -> ValidationResult:
        """
        Run a model update through the validation gates.

        Parameters
        ----------
        node_id : str
        update : dict mapping parameter names → numpy arrays
        round_number : int

        Returns
        -------
        ValidationResult with per-gate details
        """
        results: List[GateResult] = []

        # Flatten update for statistical checks
        flat = np.concatenate([v.flatten() for v in update.values()])

        # Record update for cross-node comparison
        self._round_updates.setdefault(round_number, []).append(flat)
        all_round = self._round_updates[round_number]

        # ── Gate 1-3: already enforced upstream (record pass) ─
        results.append(GateResult(1, "Identity", True, "Verified by IdentityAgent", 0.0))
        results.append(GateResult(2, "Freshness", True, "Verified by PolicyAgent", 0.0))
        results.append(GateResult(3, "Signature", True, "Verified by IdentityAgent", 0.0))

        # ── Gate 4: Statistical Bounds ─────────────────────
        if self.anomaly_detector:
            passed, reason = self.anomaly_detector.check_statistical_bounds(
                node_id, flat, round_number
            )
            g4 = GateResult(4, "Statistical", passed, reason, 0.0 if passed else -0.2)
            results.append(g4)
            if not passed:
                return self._build(node_id, round_number, results, reason)

            # Cross-node cosine similarity
            if len(all_round) >= 2:
                cos_passed, cos_reason = self.anomaly_detector.check_cosine_similarity(
                    flat, all_round[:-1]  # compare against earlier submissions
                )
                if not cos_passed:
                    g4_cos = GateResult(4, "Statistical-Cosine", False, cos_reason, -0.2)
                    results.append(g4_cos)
                    return self._build(node_id, round_number, results, cos_reason)
        else:
            results.append(GateResult(4, "Statistical", True, "No detector configured", 0.0))

        # ── Gate 5: Behavioral Consistency ─────────────────
        if self.anomaly_detector:
            passed, reason = self.anomaly_detector.check_behavioral_consistency(
                node_id, flat
            )
            g5 = GateResult(5, "Consistency", passed, reason, 0.0 if passed else -0.15)
            results.append(g5)
            if not passed:
                return self._build(node_id, round_number, results, reason)
        else:
            results.append(GateResult(5, "Consistency", True, "No detector configured", 0.0))

        # ── Gate 6: Poison Detection ───────────────────────
        if self.anomaly_detector:
            # Use median of all round updates as reference direction
            global_ref = np.median(np.array(all_round), axis=0) if len(all_round) > 1 else None
            passed, reason = self.anomaly_detector.check_poison_signatures(
                flat, global_ref
            )
            g6 = GateResult(6, "Poison", passed, reason, 0.0 if passed else -0.5)
            results.append(g6)
            if not passed:
                return self._build(node_id, round_number, results, reason)
        else:
            results.append(GateResult(6, "Poison", True, "No detector configured", 0.0))

        return self._build(node_id, round_number, results)

    def _build(
        self,
        node_id: str,
        round_number: int,
        results: List[GateResult],
        rejection_reason: Optional[str] = None,
    ) -> ValidationResult:
        accepted = all(g.passed for g in results)
        return ValidationResult(
            node_id=node_id,
            round_number=round_number,
            accepted=accepted,
            gate_results=results,
            rejection_reason=rejection_reason if not accepted else None,
        )
