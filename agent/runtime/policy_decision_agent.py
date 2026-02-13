"""
PolicyDecisionAgent — central policy evaluation point.

All policy decisions flow through this agent.  It wraps the
existing PolicyEngine and enforces default-deny semantics.
"""

import logging
from typing import Optional

from agent.runtime.base_agent import BaseAgent
from agent.runtime.message_bus import AgentRequest, AgentResponse, MessageType
from identity.agent_auth import AgentAuthenticator
from policy_engine.enforcement.policy_engine import PolicyEngine, PolicyRequest, PolicyAction
from traceability.provenance_tracker import ProvenanceTracker

logger = logging.getLogger("zt-ai-sdlc.agent.policy")


class PolicyDecisionAgent(BaseAgent):
    """
    Wraps the PolicyEngine as an executable agent.

    Every policy evaluation request is JWT-authenticated and
    permission-checked before being delegated to the engine.
    """

    def __init__(
        self,
        authenticator: AgentAuthenticator,
        policy_engine: PolicyEngine,
        provenance: Optional[ProvenanceTracker] = None,
    ):
        super().__init__(
            agent_id="aggregation-orchestrator",
            role="orchestrator",
            authenticator=authenticator,
            provenance=provenance,
        )
        self._engine = policy_engine

    def _required_permission(self, request: AgentRequest) -> Optional[str]:
        if request.message_type == MessageType.EVALUATE_POLICY:
            return "invoke_validation_pipeline"
        return None

    def _process(self, request: AgentRequest) -> AgentResponse:
        if request.message_type != MessageType.EVALUATE_POLICY:
            return AgentResponse(
                request_id=request.request_id,
                success=False,
                handler_agent=self.agent_id,
                error="PolicyDecisionAgent only handles EVALUATE_POLICY",
            )

        p = request.payload
        policy_request = PolicyRequest(
            agent_id=p.get("subject_id", request.sender_agent),
            action=p.get("action", p.get("request_type", "unknown")),
            resource=p.get("resource", ""),
            jwt_token=request.sender_token,  # Include JWT token for authentication
            node_id=p.get("subject_id", ""),
            context=p.get("context", {}),
        )

        decision = self._engine.evaluate(policy_request)

        allowed = decision.action in (PolicyAction.ALLOW,)
        return AgentResponse(
            request_id=request.request_id,
            success=allowed,
            handler_agent=self.agent_id,
            payload={
                "action": decision.action.value,
                "reason": decision.reason,
                "rule_id": decision.rule_id,
                "trust_impact": decision.trust_impact,
            },
            error=None if allowed else decision.reason,
        )
