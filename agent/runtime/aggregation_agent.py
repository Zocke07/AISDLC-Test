"""
AggregationAgent — mediates the aggregation step.

No direct function invocation of aggregation from the experiment runner.
All aggregation requests pass through this agent.
"""

import hashlib
import json
import logging
from typing import Dict, List, Optional

import numpy as np

from agent.runtime.base_agent import BaseAgent
from agent.runtime.message_bus import AgentRequest, AgentResponse, MessageType
from identity.agent_auth import AgentAuthenticator
from identity.artifact_signer import ArtifactSigner
from federated.aggregation.fedavg import federated_average
from federated.aggregation.krum import krum_aggregate
from federated.aggregation.trimmed_mean import trimmed_mean_aggregate
from federated.aggregation.trust_weighted import trust_weighted_aggregate
from trust_engine.trust_scorer import TrustScorer
from traceability.provenance_tracker import ProvenanceTracker

logger = logging.getLogger("zt-ai-sdlc.agent.aggregation")


class AggregationAgent(BaseAgent):
    """
    Executable agent that owns the aggregation step.

    Request payload for AGGREGATE_UPDATES:
        updates:       Dict[node_id, Dict[param_name, np.ndarray]]
        method:        str  ("trust_weighted" | "krum" | "trimmed_mean" | "fedavg")
        round_number:  int
    """

    def __init__(
        self,
        authenticator: AgentAuthenticator,
        trust_scorer: TrustScorer,
        artifact_signer: Optional[ArtifactSigner] = None,
        provenance: Optional[ProvenanceTracker] = None,
    ):
        # Re-use orchestrator identity (aggregation is an orchestrator action)
        super().__init__(
            agent_id="aggregation-orchestrator",
            role="orchestrator",
            authenticator=authenticator,
            provenance=provenance,
        )
        self._trust = trust_scorer
        self._signer = artifact_signer

    def _required_permission(self, request: AgentRequest) -> Optional[str]:
        if request.message_type == MessageType.AGGREGATE_UPDATES:
            return "execute_aggregation"
        return None

    def _process(self, request: AgentRequest) -> AgentResponse:
        if request.message_type != MessageType.AGGREGATE_UPDATES:
            return AgentResponse(
                request_id=request.request_id,
                success=False,
                handler_agent=self.agent_id,
                error="AggregationAgent only handles AGGREGATE_UPDATES",
            )
        return self._aggregate(request)

    # ── Aggregation handler ────────────────────────────────────

    def _aggregate(self, req: AgentRequest) -> AgentResponse:
        updates: Dict[str, dict] = req.payload["updates"]
        method: str = req.payload.get("method", "trust_weighted")
        round_number: int = req.payload.get("round_number", 0)

        if not updates:
            return AgentResponse(
                request_id=req.request_id,
                success=False,
                handler_agent=self.agent_id,
                error="No updates to aggregate",
            )

        node_ids = list(updates.keys())

        # Compute trust weights (quarantined nodes already excluded by validator)
        trust_weights = self._trust.get_trust_weights(node_ids)

        if method == "trust_weighted":
            aggregated = trust_weighted_aggregate(
                updates,
                trust_weights,
            )
        elif method == "krum":
            aggregated = krum_aggregate(updates)
        elif method == "trimmed_mean":
            aggregated = trimmed_mean_aggregate(updates)
        else:
            aggregated = federated_average(updates)

        # aggregated is np.ndarray (flat vector)
        flat = aggregated.flatten()
        content = flat.tobytes()

        # Sign the aggregated model artifact
        artifact_meta = None
        if self._signer:
            artifact_meta = self._signer.sign_artifact(
                content=content,
                creator_id=self.agent_id,
                artifact_type="model",
                trust_score=1.0,
            )

        # Content hash for provenance
        model_hash = hashlib.sha256(content).hexdigest()[:16]

        return AgentResponse(
            request_id=req.request_id,
            success=True,
            handler_agent=self.agent_id,
            payload={
                "aggregated_update": aggregated,
                "model_hash": model_hash,
                "method": method,
                "round_number": round_number,
                "participating_nodes": node_ids,
                "trust_weights": trust_weights,
                "artifact_id": artifact_meta.artifact_id if artifact_meta else None,
            },
        )
