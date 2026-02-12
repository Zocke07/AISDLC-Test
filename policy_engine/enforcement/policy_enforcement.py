"""
ZT-AI-SDLC Policy Enforcement Points (PEPs)

Each PEP intercepts operations at a trust boundary and invokes the Policy Engine
for an allow/deny/restrict decision before permitting the operation to proceed.
"""

import logging
from typing import Dict, Any, Optional
from dataclasses import dataclass
from policy_engine import PolicyEngine, PolicyRequest, PolicyAction

logger = logging.getLogger("zt-ai-sdlc.pep")


@dataclass
class EnforcementResult:
    """Result of enforcement at a PEP."""
    allowed: bool
    pep_id: str
    rule_id: str
    reason: str
    trust_impact: float


class PolicyEnforcementPoint:
    """Base class for all Policy Enforcement Points."""

    def __init__(self, pep_id: str, policy_engine: PolicyEngine):
        self.pep_id = pep_id
        self.policy_engine = policy_engine

    def enforce(self, request: PolicyRequest) -> EnforcementResult:
        """Evaluate request and return enforcement result."""
        decision = self.policy_engine.evaluate(request)
        allowed = decision.action == PolicyAction.ALLOW
        return EnforcementResult(
            allowed=allowed,
            pep_id=self.pep_id,
            rule_id=decision.rule_id,
            reason=decision.reason,
            trust_impact=decision.trust_impact,
        )


class NodeRegistrationPEP(PolicyEnforcementPoint):
    """PEP-1: Node Registration Gate"""

    def __init__(self, policy_engine: PolicyEngine):
        super().__init__("PEP-1", policy_engine)

    def enforce_registration(
        self,
        node_id: str,
        attestation: Dict[str, Any],
        registration_rate: int,
    ) -> EnforcementResult:
        request = PolicyRequest(
            agent_id="node-registrar",
            action="register_node",
            resource="node_registry",
            node_id=node_id,
            context={
                "attestation": attestation,
                "registration_rate_per_minute": registration_rate,
            },
        )
        return self.enforce(request)


class UpdateSubmissionPEP(PolicyEnforcementPoint):
    """PEP-2: Model Update Submission Gate"""

    def __init__(self, policy_engine: PolicyEngine):
        super().__init__("PEP-2", policy_engine)

    def enforce_update(
        self,
        node_id: str,
        certificate_valid: bool,
        round_nonce_match: bool,
        signature_valid: bool,
        within_statistical_bounds: bool,
        behaviorally_consistent: bool,
        poison_check_passed: bool,
    ) -> EnforcementResult:
        request = PolicyRequest(
            agent_id="aggregation-orchestrator",
            action="submit_update",
            resource="aggregation_engine",
            node_id=node_id,
            context={
                "node_certificate_valid": certificate_valid,
                "round_nonce_match": round_nonce_match,
                "signature_valid": signature_valid,
                "within_statistical_bounds": within_statistical_bounds,
                "behaviorally_consistent": behaviorally_consistent,
                "poison_check_passed": poison_check_passed,
            },
        )
        return self.enforce(request)


class ArtifactPublicationPEP(PolicyEnforcementPoint):
    """PEP-4: Artifact Publication Gate"""

    def __init__(self, policy_engine: PolicyEngine):
        super().__init__("PEP-4", policy_engine)

    def enforce_publish(
        self,
        agent_id: str,
        artifact_hash: str,
        signature_valid: bool,
        hash_valid: bool,
    ) -> EnforcementResult:
        request = PolicyRequest(
            agent_id=agent_id,
            action="publish_artifact",
            resource="artifact_store",
            artifact_hash=artifact_hash,
            context={
                "artifact_signature_valid": signature_valid,
                "artifact_hash_valid": hash_valid,
            },
        )
        return self.enforce(request)


class AgentActionPEP(PolicyEnforcementPoint):
    """PEP-5: Agent Action Gate"""

    def __init__(self, policy_engine: PolicyEngine):
        super().__init__("PEP-5", policy_engine)

    def enforce_agent_action(
        self,
        agent_id: str,
        action: str,
        resource: str,
        jwt_token: str,
        trust_score: float,
    ) -> EnforcementResult:
        request = PolicyRequest(
            agent_id=agent_id,
            action=action,
            resource=resource,
            jwt_token=jwt_token,
            context={"agent_trust_score": trust_score},
        )
        return self.enforce(request)


class ModelDeploymentPEP(PolicyEnforcementPoint):
    """PEP-7: Model Deployment Gate"""

    def __init__(self, policy_engine: PolicyEngine):
        super().__init__("PEP-7", policy_engine)

    def enforce_deployment(
        self,
        agent_id: str,
        model_hash: str,
        validation_passed: bool,
        signature_valid: bool,
    ) -> EnforcementResult:
        request = PolicyRequest(
            agent_id=agent_id,
            action="publish_artifact",
            resource="artifact_store",
            artifact_hash=model_hash,
            context={
                "artifact_signature_valid": signature_valid,
                "artifact_hash_valid": validation_passed,
            },
        )
        return self.enforce(request)
