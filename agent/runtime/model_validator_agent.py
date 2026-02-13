"""
ModelValidatorAgent — runs the 6-gate validation pipeline.

Mediates all model-update validation.  No update reaches aggregation
without passing through this agent.
"""

import logging
import hashlib
import json
from typing import Optional

import numpy as np

from agent.runtime.base_agent import BaseAgent
from agent.runtime.message_bus import AgentRequest, AgentResponse, MessageType
from identity.agent_auth import AgentAuthenticator
from federated.validation.validation_pipeline import ValidationPipeline
from trust_engine.trust_scorer import TrustScorer
from traceability.provenance_tracker import ProvenanceTracker

logger = logging.getLogger("zt-ai-sdlc.agent.validator")


class ModelValidatorAgent(BaseAgent):
    """
    Executable agent that owns the 6-gate validation pipeline.

    Request payload for VALIDATE_UPDATE:
        node_id:      str
        update:        Dict[str, np.ndarray]
        round_number: int
    """

    def __init__(
        self,
        authenticator: AgentAuthenticator,
        validation_pipeline: ValidationPipeline,
        trust_scorer: TrustScorer,
        provenance: Optional[ProvenanceTracker] = None,
    ):
        super().__init__(
            agent_id="model-validator",
            role="validator",
            authenticator=authenticator,
            provenance=provenance,
        )
        self._pipeline = validation_pipeline
        self._trust = trust_scorer

    def _required_permission(self, request: AgentRequest) -> Optional[str]:
        if request.message_type == MessageType.VALIDATE_UPDATE:
            return "execute_validation_suite"
        if request.message_type == MessageType.QUERY_TRUST:
            return "read_trust_scores"
        return None

    def _process(self, request: AgentRequest) -> AgentResponse:
        if request.message_type == MessageType.VALIDATE_UPDATE:
            return self._validate_update(request)
        if request.message_type == MessageType.QUERY_TRUST:
            return self._query_trust(request)
        return AgentResponse(
            request_id=request.request_id,
            success=False,
            handler_agent=self.agent_id,
            error=f"Unsupported: {request.message_type}",
        )

    # ── Validation handler ─────────────────────────────────────

    def _validate_update(self, req: AgentRequest) -> AgentResponse:
        node_id = req.payload["node_id"]
        update = req.payload["update"]
        round_number = req.payload["round_number"]

        result = self._pipeline.validate(
            node_id=node_id,
            update=update,
            round_number=round_number,
        )

        # Derive verification score from gates
        if result.accepted:
            verification_score = 1.0
        else:
            # Partial credit: fraction of gates passed
            passed = sum(1 for g in result.gate_results if g.passed)
            total = max(len(result.gate_results), 1)
            verification_score = passed / total * 0.5  # cap at 0.5 on failure

        # Update trust
        self._trust.update_trust(
            entity_id=node_id,
            round_number=round_number,
            gate_results={
                g.gate_name: {
                    "passed": g.passed,
                    "message": g.message,
                }
                for g in result.gate_results
            },
        )

        gate_summary = {
            g.gate_name: {"passed": g.passed, "message": g.message}
            for g in result.gate_results
        }

        # Content hash for provenance
        flat = np.concatenate([v.flatten() for v in update.values()])
        content_hash = hashlib.sha256(flat.tobytes()).hexdigest()[:16]

        return AgentResponse(
            request_id=req.request_id,
            success=result.accepted,
            handler_agent=self.agent_id,
            payload={
                "node_id": node_id,
                "accepted": result.accepted,
                "gate_results": gate_summary,
                "rejection_reason": result.rejection_reason,
                "content_hash": content_hash,
                "trust_score": self._trust.get_score(node_id),
            },
            error=result.rejection_reason if not result.accepted else None,
        )

    def _query_trust(self, req: AgentRequest) -> AgentResponse:
        node_id = req.payload.get("node_id")
        score = self._trust.get_score(node_id) if node_id else 0.0
        return AgentResponse(
            request_id=req.request_id,
            success=True,
            handler_agent=self.agent_id,
            payload={"node_id": node_id, "trust_score": score},
        )
