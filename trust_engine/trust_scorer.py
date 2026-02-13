"""
ZT-AI-SDLC Multi-Dimensional Trust Scorer

Replaces simple EMA with a three-dimensional trust model:
  1. Integrity score   — validation gate pass/fail history
  2. Consistency score — behavioral stability over time
  3. Availability score — participation rate and responsiveness

Trust update:
  T(t) = w_i·I(t) + w_c·C(t) + w_a·A(t) − decay − penalty

Properties:
  - Penalises slow-burn attacks (consistency decay on repeated marginal passes)
  - Includes time-based decay factor
  - Supports trust recovery after re-registration
  - Lightweight: no ML-based trust model
"""

import logging
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional

logger = logging.getLogger("zt-ai-sdlc.trust")


@dataclass
class TrustEvent:
    """A single trust evaluation event."""
    entity_id: str
    round_number: int
    integrity_score: float
    consistency_score: float
    availability_score: float
    composite_before: float
    composite_after: float
    penalty: float
    reason: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())


@dataclass
class TrustProfile:
    """Per-entity multi-dimensional trust state."""
    integrity: float = 0.6
    consistency: float = 0.6
    availability: float = 1.0
    composite: float = 0.6
    rounds_participated: int = 0
    rounds_expected: int = 0
    consecutive_failures: int = 0
    consecutive_marginal: int = 0  # passes that barely cleared thresholds
    last_update_round: int = -1
    probation_remaining: int = 0


class TrustScorer:
    """
    Multi-dimensional trust scorer with decay and slow-burn detection.

    Dimensions:
      Integrity   — fraction of validation gates passed (EMA)
      Consistency — cosine similarity stability of updates (EMA)
      Availability — fraction of rounds with timely participation

    Composite:
      T = w_i*I + w_c*C + w_a*A − decay_penalty
    """

    def __init__(
        self,
        alpha: float = 0.7,
        initial_node_trust: float = 0.6,
        initial_agent_trust: float = 1.0,
        full_threshold: float = 0.8,
        restricted_threshold: float = 0.5,
        integrity_weight: float = 0.4,
        consistency_weight: float = 0.35,
        availability_weight: float = 0.25,
        decay_rate: float = 0.02,
        marginal_threshold: float = 0.85,  # Raised from 0.7 to detect moderate slow-burn (3/4 gates = 0.75)
        slow_burn_window: int = 2,  # Reduced from 5 to detect attacks faster
    ):
        self.alpha = alpha
        self.initial_node_trust = initial_node_trust
        self.initial_agent_trust = initial_agent_trust
        self.full_threshold = full_threshold
        self.restricted_threshold = restricted_threshold

        self.w_i = integrity_weight
        self.w_c = consistency_weight
        self.w_a = availability_weight
        self.decay_rate = decay_rate
        self.marginal_threshold = marginal_threshold
        self.slow_burn_window = slow_burn_window

        self.profiles: Dict[str, TrustProfile] = {}
        self.history: Dict[str, List[TrustEvent]] = {}

    # ── Initialisation ─────────────────────────────────────────

    def initialize_node(self, node_id: str, trust: Optional[float] = None):
        t = trust if trust is not None else self.initial_node_trust
        self.profiles[node_id] = TrustProfile(
            integrity=t, consistency=t, availability=1.0, composite=t,
        )
        self.history[node_id] = []
        logger.info(f"Initialized node {node_id} trust={t:.2f}")

    def initialize_agent(self, agent_id: str, trust: Optional[float] = None):
        t = trust if trust is not None else self.initial_agent_trust
        self.profiles[agent_id] = TrustProfile(
            integrity=t, consistency=t, availability=1.0, composite=t,
        )
        self.history[agent_id] = []

    # ── Trust update ───────────────────────────────────────────

    def update_trust(
        self,
        entity_id: str,
        round_number: int,
        gate_results: Optional[Dict[str, dict]] = None,
        participated: bool = True,
        additional_penalty: float = 0.0,
        reason: str = "",
    ) -> float:
        """
        Update multi-dimensional trust for an entity.

        gate_results: {gate_name: {"passed": bool, "message": str}}
        """
        if entity_id not in self.profiles:
            self.initialize_node(entity_id)

        p = self.profiles[entity_id]
        old_composite = p.composite

        # ── 1. Integrity dimension ─────────────────────────
        if gate_results:
            gates = list(gate_results.values())
            total_gates = max(len(gates), 1)
            passed_gates = sum(1 for g in gates if g.get("passed", False))
            integrity_outcome = passed_gates / total_gates
        else:
            integrity_outcome = 1.0 if participated else 0.0

        p.integrity = self.alpha * p.integrity + (1 - self.alpha) * integrity_outcome

        # ── 2. Consistency dimension ───────────────────────
        # Detect marginal passes (slow-burn indicator)
        if gate_results and 0.5 < integrity_outcome < self.marginal_threshold:
            p.consecutive_marginal += 1
        else:
            p.consecutive_marginal = max(0, p.consecutive_marginal - 1)

        # Slow-burn penalty: repeated marginal passes
        slow_burn_penalty = 0.0
        if p.consecutive_marginal >= self.slow_burn_window:
            slow_burn_penalty = 0.05 * (p.consecutive_marginal - self.slow_burn_window + 1)
            logger.warning(
                f"Slow-burn detected for {entity_id}: "
                f"{p.consecutive_marginal} consecutive marginal passes"
            )

        if integrity_outcome >= self.marginal_threshold:
            consistency_signal = 1.0
            p.consecutive_failures = 0
        elif integrity_outcome > 0.0:
            consistency_signal = 0.5
            p.consecutive_failures = 0
        else:
            consistency_signal = 0.0
            p.consecutive_failures += 1

        p.consistency = (
            self.alpha * p.consistency
            + (1 - self.alpha) * consistency_signal
            - slow_burn_penalty
        )
        p.consistency = max(0.0, min(1.0, p.consistency))

        # ── 3. Availability dimension ──────────────────────
        p.rounds_expected += 1
        if participated:
            p.rounds_participated += 1
        p.availability = p.rounds_participated / max(p.rounds_expected, 1)

        # ── 4. Time-based decay ────────────────────────────
        rounds_since = round_number - p.last_update_round
        decay = self.decay_rate * max(0, rounds_since - 1) if p.last_update_round >= 0 else 0
        p.last_update_round = round_number

        # ── 5. Failure escalation ──────────────────────────
        escalation = 0.0
        if p.consecutive_failures >= 3:
            escalation = 0.05 * (p.consecutive_failures - 2)

        # ── 6. Probation ──────────────────────────────────
        probation_penalty = 0.02 if p.probation_remaining > 0 else 0.0
        if p.probation_remaining > 0:
            p.probation_remaining -= 1

        # ── Composite ─────────────────────────────────────
        total_penalty = additional_penalty + decay + escalation + probation_penalty
        p.composite = (
            self.w_i * p.integrity
            + self.w_c * p.consistency
            + self.w_a * p.availability
            - total_penalty
        )
        p.composite = max(0.0, min(1.0, p.composite))

        # Record event
        event = TrustEvent(
            entity_id=entity_id,
            round_number=round_number,
            integrity_score=p.integrity,
            consistency_score=p.consistency,
            availability_score=p.availability,
            composite_before=old_composite,
            composite_after=p.composite,
            penalty=total_penalty,
            reason=reason,
        )
        self.history[entity_id].append(event)

        logger.info(
            f"Trust update: {entity_id} r={round_number} "
            f"I={p.integrity:.3f} C={p.consistency:.3f} A={p.availability:.3f} "
            f"T: {old_composite:.3f}→{p.composite:.3f} pen={total_penalty:.3f}"
        )
        return p.composite

    # ── Queries ────────────────────────────────────────────────

    def get_score(self, entity_id: str) -> float:
        p = self.profiles.get(entity_id)
        return p.composite if p else 0.0

    def get_profile(self, entity_id: str) -> Optional[TrustProfile]:
        return self.profiles.get(entity_id)

    def get_participation_level(self, entity_id: str) -> str:
        s = self.get_score(entity_id)
        if s >= self.full_threshold:
            return "full"
        if s >= self.restricted_threshold:
            return "restricted"
        return "quarantined"

    def is_quarantined(self, entity_id: str) -> bool:
        return self.get_participation_level(entity_id) == "quarantined"

    def get_trust_weights(self, node_ids: list) -> Dict[str, float]:
        """Proportional weights for non-quarantined nodes."""
        active = {
            nid: self.get_score(nid)
            for nid in node_ids
            if not self.is_quarantined(nid)
        }
        if not active:
            return {}
        total = sum(active.values())
        if total == 0:
            n = len(active)
            return {nid: 1.0 / n for nid in active}
        return {nid: s / total for nid, s in active.items()}

    def get_all_scores(self) -> Dict[str, float]:
        return {eid: p.composite for eid, p in self.profiles.items()}

    def get_history(self, entity_id: str) -> List[TrustEvent]:
        return self.history.get(entity_id, [])

    # ── Recovery ───────────────────────────────────────────────

    def reset_for_reregistration(
        self, entity_id: str, new_trust: float = 0.4, probation_rounds: int = 5
    ):
        """Reset trust on re-registration with probation period."""
        self.profiles[entity_id] = TrustProfile(
            integrity=new_trust,
            consistency=new_trust,
            availability=0.5,
            composite=new_trust,
            probation_remaining=probation_rounds,
        )
        logger.info(
            f"Re-registration trust reset: {entity_id} → {new_trust} "
            f"({probation_rounds}-round probation)"
        )
