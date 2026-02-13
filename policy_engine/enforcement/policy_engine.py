"""
ZT-AI-SDLC Policy Decision Point (PDP)

Evaluates policy rules against request context and returns allow/deny/restrict decisions.
This is the core Zero-Trust decision-making component.
"""

import yaml
import hashlib
import logging
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime

logger = logging.getLogger("zt-ai-sdlc.policy")


class PolicyAction(Enum):
    ALLOW = "allow"
    DENY = "deny"
    RESTRICT = "restrict"
    FLAG = "flag_for_review"


@dataclass
class PolicyDecision:
    """Result of a policy evaluation."""
    action: PolicyAction
    reason: str
    rule_id: str
    trust_impact: float = 0.0
    log_level: str = "info"
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())


@dataclass
class PolicyRequest:
    """Incoming request to evaluate."""
    agent_id: str
    action: str
    resource: str
    jwt_token: Optional[str] = None
    node_id: Optional[str] = None
    artifact_hash: Optional[str] = None
    context: Dict[str, Any] = field(default_factory=dict)


class PolicyEngine:
    """
    Policy Decision Point — evaluates requests against loaded policies.
    
    Design principles:
    - Default deny: if no policy explicitly allows, the request is denied
    - Explicit deny overrides allow
    - All decisions are logged with full context
    """

    def __init__(self, policy_dir: str):
        self.policies: Dict[str, dict] = {}
        self.decision_log: List[PolicyDecision] = []
        self._load_policies(policy_dir)

    def _load_policies(self, policy_dir: str):
        """Load all YAML policy files from the policy directory."""
        policy_path = Path(policy_dir)
        if not policy_path.exists():
            raise FileNotFoundError(f"Policy directory not found: {policy_dir}")

        for policy_file in policy_path.glob("*.yaml"):
            with open(policy_file, "r") as f:
                policy_data = yaml.safe_load(f)
                if policy_data and "policy" in policy_data:
                    policy_id = policy_data["policy"]["id"]
                    self.policies[policy_id] = policy_data
                    logger.info(f"Loaded policy: {policy_id} from {policy_file.name}")

    def evaluate(self, request: PolicyRequest) -> PolicyDecision:
        """
        Evaluate a request against all applicable policies.
        
        Returns the most restrictive decision (deny > restrict > flag > allow).
        """
        decisions: List[PolicyDecision] = []

        # Default deny — must have explicit allow
        default_decision = PolicyDecision(
            action=PolicyAction.DENY,
            reason="No policy explicitly allows this action (default deny)",
            rule_id="DEFAULT-DENY",
            trust_impact=0.0,
            log_level="warning",
        )

        for policy_id, policy_data in self.policies.items():
            decision = self._evaluate_single_policy(request, policy_id, policy_data)
            if decision is not None:
                decisions.append(decision)

        if not decisions:
            self._log_decision(request, default_decision)
            return default_decision

        # Most restrictive decision wins
        final = self._most_restrictive(decisions)
        self._log_decision(request, final)
        return final

    def _evaluate_single_policy(
        self, request: PolicyRequest, policy_id: str, policy_data: dict
    ) -> Optional[PolicyDecision]:
        """Evaluate request against a single policy. Returns None if policy is not applicable."""
        # Agent authorization check
        if policy_id == "POL-AGENT-AUTH":
            return self._evaluate_agent_auth(request, policy_data)
        
        # Node registration check
        if policy_id == "POL-NODE-REG":
            return self._evaluate_node_registration(request, policy_data)
        
        # Update validation check
        if policy_id == "POL-UPDATE-VAL":
            return self._evaluate_update_validation(request, policy_data)
        
        # Artifact integrity check
        if policy_id == "POL-ARTIFACT-INT":
            return self._evaluate_artifact_integrity(request, policy_data)

        return None

    def _evaluate_agent_auth(
        self, request: PolicyRequest, policy_data: dict
    ) -> PolicyDecision:
        """Evaluate agent authorization policy."""
        rules = policy_data.get("rules", {})
        known_agents = rules.get("known_agents", {}).get("whitelist", [])

        # For agent actions, check agent_id against whitelist
        # For node actions (submit_update), this policy doesn't apply - node auth is in update_validation
        if request.action in ("submit_update", "register_node"):
            # Node actions are validated by other policies, not agent auth
            return None

        # Check if agent is in whitelist
        if request.agent_id not in known_agents:
            return PolicyDecision(
                action=PolicyAction.DENY,
                reason=f"Agent '{request.agent_id}' not in known agents whitelist",
                rule_id="AA-WHITELIST",
                trust_impact=-0.5,
                log_level="critical",
            )

        # Check JWT presence
        if request.jwt_token is None:
            return PolicyDecision(
                action=PolicyAction.DENY,
                reason="JWT token required but not provided",
                rule_id="AA-001",
                trust_impact=-0.3,
                log_level="critical",
            )

        # Check trust score from context
        trust_score = request.context.get("agent_trust_score", 1.0)
        min_trust = 0.5  # From agent-schema.yaml
        if trust_score < min_trust:
            return PolicyDecision(
                action=PolicyAction.DENY,
                reason=f"Agent trust score {trust_score} below minimum {min_trust}",
                rule_id="AA-006",
                trust_impact=0.0,
                log_level="critical",
            )

        return PolicyDecision(
            action=PolicyAction.ALLOW,
            reason="Agent authenticated and authorized",
            rule_id="AA-PASS",
            trust_impact=0.0,
            log_level="info",
        )

    def _evaluate_node_registration(
        self, request: PolicyRequest, policy_data: dict
    ) -> Optional[PolicyDecision]:
        """Evaluate node registration policy."""
        if request.action != "register_node":
            return None

        # Check attestation
        attestation = request.context.get("attestation")
        if attestation is None:
            return PolicyDecision(
                action=PolicyAction.DENY,
                reason="Node registration requires attestation data",
                rule_id="NR-001",
                trust_impact=-0.3,
                log_level="critical",
            )

        # Check rate limiting
        reg_rate = request.context.get("registration_rate_per_minute", 0)
        if reg_rate > 2:
            return PolicyDecision(
                action=PolicyAction.DENY,
                reason=f"Registration rate {reg_rate}/min exceeds limit of 2/min",
                rule_id="NR-002",
                trust_impact=0.0,
                log_level="warning",
            )

        return PolicyDecision(
            action=PolicyAction.ALLOW,
            reason="Node registration checks passed",
            rule_id="NR-PASS",
            trust_impact=0.0,
            log_level="info",
        )

    def _evaluate_update_validation(
        self, request: PolicyRequest, policy_data: dict
    ) -> Optional[PolicyDecision]:
        """Evaluate model update validation policy."""
        if request.action != "submit_update":
            return None

        # Gate 1: Identity
        node_valid = request.context.get("node_certificate_valid", False)
        if not node_valid:
            return PolicyDecision(
                action=PolicyAction.DENY,
                reason="Node certificate invalid or revoked",
                rule_id="UV-001",
                trust_impact=-0.3,
                log_level="critical",
            )

        # Gate 2: Freshness
        round_match = request.context.get("round_nonce_match", False)
        if not round_match:
            return PolicyDecision(
                action=PolicyAction.DENY,
                reason="Update round nonce does not match current round (possible replay)",
                rule_id="UV-002",
                trust_impact=-0.4,
                log_level="critical",
            )

        # Gate 3: Signature
        sig_valid = request.context.get("signature_valid", False)
        if not sig_valid:
            return PolicyDecision(
                action=PolicyAction.DENY,
                reason="Update cryptographic signature verification failed",
                rule_id="UV-003",
                trust_impact=-0.5,
                log_level="critical",
            )

        # Gate 4: Statistical bounds
        within_bounds = request.context.get("within_statistical_bounds", True)
        if not within_bounds:
            return PolicyDecision(
                action=PolicyAction.DENY,
                reason="Update gradient norm outside expected statistical bounds",
                rule_id="UV-004",
                trust_impact=-0.2,
                log_level="warning",
            )

        # Gate 5: Behavioral consistency
        consistent = request.context.get("behaviorally_consistent", True)
        if not consistent:
            return PolicyDecision(
                action=PolicyAction.FLAG,
                reason="Update deviates from node's historical behavior pattern",
                rule_id="UV-005",
                trust_impact=-0.15,
                log_level="warning",
            )

        # Gate 6: Poison detection
        poison_free = request.context.get("poison_check_passed", True)
        if not poison_free:
            return PolicyDecision(
                action=PolicyAction.DENY,
                reason="Update matches known poisoning signature",
                rule_id="UV-006",
                trust_impact=-0.5,
                log_level="critical",
            )

        return PolicyDecision(
            action=PolicyAction.ALLOW,
            reason="All 6 validation gates passed",
            rule_id="UV-PASS",
            trust_impact=0.0,
            log_level="info",
        )

    def _evaluate_artifact_integrity(
        self, request: PolicyRequest, policy_data: dict
    ) -> Optional[PolicyDecision]:
        """Evaluate artifact integrity policy."""
        if request.action not in ("publish_artifact", "consume_artifact"):
            return None

        # Check signature
        signature_valid = request.context.get("artifact_signature_valid", False)
        if not signature_valid:
            return PolicyDecision(
                action=PolicyAction.DENY,
                reason="Artifact signature verification failed",
                rule_id="AI-002",
                trust_impact=-0.3,
                log_level="critical",
            )

        # Check content hash
        hash_valid = request.context.get("artifact_hash_valid", False)
        if not hash_valid:
            return PolicyDecision(
                action=PolicyAction.DENY,
                reason="Artifact content hash mismatch (possible tampering)",
                rule_id="AI-003",
                trust_impact=-0.5,
                log_level="critical",
            )

        return PolicyDecision(
            action=PolicyAction.ALLOW,
            reason="Artifact integrity verified",
            rule_id="AI-PASS",
            trust_impact=0.0,
            log_level="info",
        )

    def _most_restrictive(self, decisions: List[PolicyDecision]) -> PolicyDecision:
        """Return the most restrictive decision from a list."""
        priority = {
            PolicyAction.DENY: 0,
            PolicyAction.RESTRICT: 1,
            PolicyAction.FLAG: 2,
            PolicyAction.ALLOW: 3,
        }
        return min(decisions, key=lambda d: priority.get(d.action, 3))

    def _log_decision(self, request: PolicyRequest, decision: PolicyDecision):
        """Log policy decision for audit trail."""
        self.decision_log.append(decision)
        log_msg = (
            f"[{decision.rule_id}] {decision.action.value}: "
            f"agent={request.agent_id} action={request.action} "
            f"resource={request.resource} reason='{decision.reason}'"
        )
        if decision.log_level == "critical":
            logger.critical(log_msg)
        elif decision.log_level == "warning":
            logger.warning(log_msg)
        else:
            logger.info(log_msg)
