"""
ZT-AI-SDLC Trust Scorer

Implements the exponential moving average trust model for continuous
runtime trust evaluation of nodes and agents.
"""

import logging
from typing import Dict, Optional
from dataclasses import dataclass, field
from datetime import datetime

logger = logging.getLogger("zt-ai-sdlc.trust")


@dataclass
class TrustEvent:
    """A single trust evaluation event."""
    entity_id: str
    round_number: int
    verification_outcome: float  # 0.0 (failed) to 1.0 (all gates passed)
    trust_score_before: float
    trust_score_after: float
    trust_penalty: float  # Additional penalty beyond normal EMA
    reason: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())


class TrustScorer:
    """
    Computes and manages trust scores using exponential moving average.
    
    T(t) = alpha * T(t-1) + (1-alpha) * V(t) - penalty
    
    Where:
        alpha: Decay factor (0.7 default — recent behavior weighted more)
        V(t): Verification outcome at round t (1.0 = passed, 0.0 = failed)
        penalty: Additional trust reduction for severe violations
    """

    def __init__(
        self,
        alpha: float = 0.7,
        initial_node_trust: float = 0.6,
        initial_agent_trust: float = 1.0,
        full_threshold: float = 0.8,
        restricted_threshold: float = 0.5,
    ):
        self.alpha = alpha
        self.initial_node_trust = initial_node_trust
        self.initial_agent_trust = initial_agent_trust
        self.full_threshold = full_threshold
        self.restricted_threshold = restricted_threshold

        # Current trust scores
        self.scores: Dict[str, float] = {}
        # Trust history for analysis
        self.history: Dict[str, list] = {}

    def initialize_node(self, node_id: str, trust: Optional[float] = None):
        """Initialize a new node's trust score."""
        score = trust if trust is not None else self.initial_node_trust
        self.scores[node_id] = score
        self.history[node_id] = []
        logger.info(f"Initialized node {node_id} with trust score {score}")

    def initialize_agent(self, agent_id: str, trust: Optional[float] = None):
        """Initialize a new agent's trust score."""
        score = trust if trust is not None else self.initial_agent_trust
        self.scores[agent_id] = score
        self.history[agent_id] = []
        logger.info(f"Initialized agent {agent_id} with trust score {score}")

    def update(
        self,
        entity_id: str,
        round_number: int,
        verification_outcome: float,
        additional_penalty: float = 0.0,
        reason: str = "",
    ) -> float:
        """
        Update trust score for an entity based on verification outcome.
        
        Args:
            entity_id: Node or agent ID
            round_number: Current federated round
            verification_outcome: 0.0 to 1.0 (how well verification went)
            additional_penalty: Extra trust reduction for severe violations
            reason: Human-readable reason for the update
            
        Returns:
            Updated trust score
        """
        if entity_id not in self.scores:
            raise ValueError(f"Entity {entity_id} not initialized in trust store")

        old_score = self.scores[entity_id]

        # Exponential moving average
        new_score = self.alpha * old_score + (1 - self.alpha) * verification_outcome

        # Apply additional penalty (clamped to [0.0, 1.0])
        new_score = max(0.0, min(1.0, new_score - additional_penalty))

        self.scores[entity_id] = new_score

        # Record event
        event = TrustEvent(
            entity_id=entity_id,
            round_number=round_number,
            verification_outcome=verification_outcome,
            trust_score_before=old_score,
            trust_score_after=new_score,
            trust_penalty=additional_penalty,
            reason=reason,
        )
        self.history[entity_id].append(event)

        logger.info(
            f"Trust update: {entity_id} round={round_number} "
            f"V={verification_outcome:.2f} penalty={additional_penalty:.2f} "
            f"score: {old_score:.3f} → {new_score:.3f} ({reason})"
        )

        return new_score

    def get_score(self, entity_id: str) -> float:
        """Get current trust score for an entity."""
        return self.scores.get(entity_id, 0.0)

    def get_participation_level(self, entity_id: str) -> str:
        """Determine participation level based on trust score."""
        score = self.get_score(entity_id)
        if score >= self.full_threshold:
            return "full"
        elif score >= self.restricted_threshold:
            return "restricted"
        else:
            return "quarantined"

    def is_quarantined(self, entity_id: str) -> bool:
        """Check if entity is quarantined."""
        return self.get_participation_level(entity_id) == "quarantined"

    def get_trust_weights(self, node_ids: list) -> Dict[str, float]:
        """
        Compute trust-based weights for aggregation.
        
        Weights are proportional to trust scores (only for non-quarantined nodes).
        Returns normalized weights that sum to 1.0.
        """
        active_scores = {
            nid: self.scores.get(nid, 0.0)
            for nid in node_ids
            if not self.is_quarantined(nid)
        }

        if not active_scores:
            return {}

        total = sum(active_scores.values())
        if total == 0:
            # All active nodes have zero trust — equal weights
            n = len(active_scores)
            return {nid: 1.0 / n for nid in active_scores}

        return {nid: score / total for nid, score in active_scores.items()}

    def get_history(self, entity_id: str) -> list:
        """Get trust score history for an entity."""
        return self.history.get(entity_id, [])

    def get_all_scores(self) -> Dict[str, float]:
        """Get all current trust scores."""
        return dict(self.scores)

    def reset_for_reregistration(self, entity_id: str, new_trust: float = 0.4):
        """Reset trust for a re-registering entity (lower than initial)."""
        self.scores[entity_id] = new_trust
        logger.info(f"Re-registration trust reset: {entity_id} → {new_trust}")
