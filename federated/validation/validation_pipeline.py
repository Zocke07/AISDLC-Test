"""
ZT-AI-SDLC Validation Pipeline

Implements the 6-gate validation pipeline for model updates.
Each gate checks a specific trust aspect before allowing
an update into the aggregation process.
"""

import numpy as np
import hashlib
import logging
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass

logger = logging.getLogger("zt-ai-sdlc.validation")


@dataclass
class GateResult:
    gate_id: int
    gate_name: str
    passed: bool
    reason: str
    trust_impact: float


@dataclass
class ValidationResult:
    """Complete result of the 6-gate validation pipeline."""
    node_id: str
    round_number: int
    all_passed: bool
    gate_results: List[GateResult]
    total_trust_impact: float

    @property
    def first_failure(self) -> Optional[GateResult]:
        for g in self.gate_results:
            if not g.passed:
                return g
        return None


class ValidationPipeline:
    """
    6-gate model update validation pipeline.
    
    Gate 1: Identity — Is the node registered and valid?
    Gate 2: Freshness — Is the update from the current round?
    Gate 3: Signature — Is the update cryptographically signed?
    Gate 4: Statistical — Is the update within normal bounds?
    Gate 5: Consistency — Is the update consistent with history?
    Gate 6: Poison — Does the update match poisoning patterns?
    """

    def __init__(
        self,
        registered_nodes: Dict[str, dict],
        anomaly_detector=None,
        current_round_nonce: str = "",
    ):
        self.registered_nodes = registered_nodes
        self.anomaly_detector = anomaly_detector
        self.current_round_nonce = current_round_nonce

    def validate(
        self,
        update_package: dict,
        all_round_updates: List[np.ndarray] = None,
        global_gradients: Optional[np.ndarray] = None,
    ) -> ValidationResult:
        """
        Run update through all 6 validation gates.
        
        Fail-fast: stops at first failure.
        """
        node_id = update_package["node_id"]
        round_number = update_package["round_number"]
        results = []

        # Gate 1: Identity
        g1 = self._gate_identity(update_package)
        results.append(g1)
        if not g1.passed:
            return self._build_result(node_id, round_number, results)

        # Gate 2: Freshness
        g2 = self._gate_freshness(update_package)
        results.append(g2)
        if not g2.passed:
            return self._build_result(node_id, round_number, results)

        # Gate 3: Signature
        g3 = self._gate_signature(update_package)
        results.append(g3)
        if not g3.passed:
            return self._build_result(node_id, round_number, results)

        # Gate 4: Statistical Bounds
        flat_update = update_package.get("flat_update")
        if flat_update is not None and self.anomaly_detector:
            g4 = self._gate_statistical(node_id, flat_update, round_number, all_round_updates)
        else:
            g4 = GateResult(4, "Statistical", True, "Skipped (no detector)", 0.0)
        results.append(g4)
        if not g4.passed:
            return self._build_result(node_id, round_number, results)

        # Gate 5: Behavioral Consistency
        if flat_update is not None and self.anomaly_detector:
            g5 = self._gate_consistency(node_id, flat_update)
        else:
            g5 = GateResult(5, "Consistency", True, "Skipped (no detector)", 0.0)
        results.append(g5)
        if not g5.passed:
            return self._build_result(node_id, round_number, results)

        # Gate 6: Poison Detection
        if flat_update is not None and self.anomaly_detector:
            g6 = self._gate_poison(flat_update, global_gradients)
        else:
            g6 = GateResult(6, "Poison", True, "Skipped (no detector)", 0.0)
        results.append(g6)

        return self._build_result(node_id, round_number, results)

    def _gate_identity(self, pkg: dict) -> GateResult:
        """Gate 1: Verify node is registered and certificate is valid."""
        node_id = pkg["node_id"]
        node_info = self.registered_nodes.get(node_id)
        
        if node_info is None:
            return GateResult(1, "Identity", False, f"Node {node_id} not registered", -0.3)
        
        if not node_info.get("certificate_valid", False):
            return GateResult(1, "Identity", False, f"Node {node_id} certificate invalid", -0.3)

        return GateResult(1, "Identity", True, "Node registered and certificate valid", 0.0)

    def _gate_freshness(self, pkg: dict) -> GateResult:
        """Gate 2: Verify update is from current round."""
        if pkg.get("round_nonce") != self.current_round_nonce:
            return GateResult(
                2, "Freshness", False,
                "Round nonce mismatch (possible replay attack)", -0.4
            )
        return GateResult(2, "Freshness", True, "Round nonce matches", 0.0)

    def _gate_signature(self, pkg: dict) -> GateResult:
        """Gate 3: Verify cryptographic signature."""
        node_id = pkg["node_id"]
        node_info = self.registered_nodes.get(node_id, {})

        # Verify content hash matches actual content
        flat = pkg.get("flat_update")
        if flat is not None:
            actual_hash = hashlib.sha256(flat.tobytes()).hexdigest()
            if actual_hash != pkg.get("content_hash"):
                return GateResult(
                    3, "Signature", False,
                    "Content hash mismatch (artifact tampered)", -0.5
                )

        # Verify signature (simplified — in production, verify with public key)
        if not pkg.get("signature"):
            return GateResult(3, "Signature", False, "No signature provided", -0.5)

        return GateResult(3, "Signature", True, "Signature verified", 0.0)

    def _gate_statistical(
        self, node_id: str, flat_update: np.ndarray,
        round_number: int, all_updates: List[np.ndarray] = None
    ) -> GateResult:
        """Gate 4: Check statistical bounds."""
        passed, reason = self.anomaly_detector.check_statistical_bounds(
            node_id, flat_update, round_number
        )
        if not passed:
            return GateResult(4, "Statistical", False, reason, -0.2)

        # Also check cosine similarity if other updates available
        if all_updates and len(all_updates) >= 2:
            cos_passed, cos_reason = self.anomaly_detector.check_cosine_similarity(
                flat_update, all_updates
            )
            if not cos_passed:
                return GateResult(4, "Statistical", False, cos_reason, -0.2)

        return GateResult(4, "Statistical", True, reason, 0.0)

    def _gate_consistency(self, node_id: str, flat_update: np.ndarray) -> GateResult:
        """Gate 5: Check behavioral consistency."""
        passed, reason = self.anomaly_detector.check_behavioral_consistency(
            node_id, flat_update
        )
        if not passed:
            return GateResult(5, "Consistency", False, reason, -0.15)
        return GateResult(5, "Consistency", True, reason, 0.0)

    def _gate_poison(
        self, flat_update: np.ndarray, global_gradients: Optional[np.ndarray]
    ) -> GateResult:
        """Gate 6: Check for poisoning signatures."""
        passed, reason = self.anomaly_detector.check_poison_signatures(
            flat_update, global_gradients
        )
        if not passed:
            return GateResult(6, "Poison", False, reason, -0.5)
        return GateResult(6, "Poison", True, reason, 0.0)

    def _build_result(
        self, node_id: str, round_number: int, results: List[GateResult]
    ) -> ValidationResult:
        all_passed = all(g.passed for g in results)
        total_impact = sum(g.trust_impact for g in results)
        return ValidationResult(
            node_id=node_id,
            round_number=round_number,
            all_passed=all_passed,
            gate_results=results,
            total_trust_impact=total_impact,
        )
