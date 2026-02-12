"""
ZT-AI-SDLC Agent Authentication

JWT-based authentication for SDLC agents.
"""

import json
import hashlib
import hmac
import base64
import logging
from datetime import datetime, timedelta
from typing import Dict, Optional
from dataclasses import dataclass

logger = logging.getLogger("zt-ai-sdlc.agent_auth")

# Known agent roles and their permissions
AGENT_ROLES = {
    "validator": {
        "agent_id": "model-validator",
        "permissions": [
            "read_global_model", "execute_validation_suite",
            "produce_validation_report", "flag_anomaly",
            "read_trust_scores", "query_training_logs",
        ],
    },
    "auditor": {
        "agent_id": "security-auditor",
        "permissions": [
            "read_all_logs", "read_trust_scores",
            "read_policy_violations", "produce_audit_report",
            "flag_security_incident", "query_node_registry",
        ],
    },
    "orchestrator": {
        "agent_id": "aggregation-orchestrator",
        "permissions": [
            "initiate_round", "distribute_global_model",
            "invoke_validation_pipeline", "execute_aggregation",
            "sign_global_model", "update_trust_scores", "query_node_status",
        ],
    },
    "registrar": {
        "agent_id": "node-registrar",
        "permissions": [
            "issue_certificate", "revoke_certificate",
            "register_node", "deregister_node",
            "query_node_status", "read_trust_scores", "verify_attestation",
        ],
    },
    "qa": {
        "agent_id": "qa-validation",
        "permissions": [
            "execute_test_suite", "read_global_model",
            "read_validation_dataset", "produce_test_report",
            "read_trust_scores", "query_training_logs",
        ],
    },
}


@dataclass
class AgentToken:
    """JWT-like token for agent authentication."""
    iss: str  # Issuer
    sub: str  # Subject (agent_id)
    role: str  # Role
    permissions: list  # Permitted actions
    iat: str  # Issued at
    exp: str  # Expiry


class AgentAuthenticator:
    """
    Manages agent JWT token creation and verification.
    
    Uses HMAC-SHA256 for token signing (simplified for experiments).
    """

    def __init__(self, secret_key: str = "zt-ai-sdlc-secret", ttl_seconds: int = 3600):
        self.secret_key = secret_key.encode()
        self.ttl_seconds = ttl_seconds
        self.issued_tokens: Dict[str, AgentToken] = {}

    def issue_token(self, agent_id: str, role: str) -> Optional[str]:
        """Issue a JWT token for an agent."""
        if role not in AGENT_ROLES:
            logger.error(f"Unknown role: {role}")
            return None

        if AGENT_ROLES[role]["agent_id"] != agent_id:
            logger.error(f"Agent {agent_id} does not match role {role}")
            return None

        now = datetime.utcnow()
        token_data = AgentToken(
            iss="zt-ai-sdlc-authority",
            sub=agent_id,
            role=role,
            permissions=AGENT_ROLES[role]["permissions"],
            iat=now.isoformat(),
            exp=(now + timedelta(seconds=self.ttl_seconds)).isoformat(),
        )

        # Create JWT-like token (header.payload.signature)
        header = base64.urlsafe_b64encode(
            json.dumps({"alg": "HS256", "typ": "JWT"}).encode()
        ).decode()

        payload = base64.urlsafe_b64encode(
            json.dumps({
                "iss": token_data.iss,
                "sub": token_data.sub,
                "role": token_data.role,
                "permissions": token_data.permissions,
                "iat": token_data.iat,
                "exp": token_data.exp,
            }).encode()
        ).decode()

        signature = hmac.new(
            self.secret_key,
            f"{header}.{payload}".encode(),
            hashlib.sha256,
        ).hexdigest()

        token = f"{header}.{payload}.{signature}"
        self.issued_tokens[agent_id] = token_data
        logger.info(f"Issued token for agent {agent_id} (role={role})")
        return token

    def verify_token(self, token: str) -> Optional[AgentToken]:
        """Verify a JWT token and return decoded claims."""
        try:
            parts = token.split(".")
            if len(parts) != 3:
                return None

            header, payload, signature = parts

            # Verify signature
            expected_sig = hmac.new(
                self.secret_key,
                f"{header}.{payload}".encode(),
                hashlib.sha256,
            ).hexdigest()

            if not hmac.compare_digest(signature, expected_sig):
                logger.warning("Token signature verification failed")
                return None

            # Decode payload
            payload_data = json.loads(base64.urlsafe_b64decode(payload + "=="))

            # Check expiry
            exp = datetime.fromisoformat(payload_data["exp"])
            if datetime.utcnow() > exp:
                logger.warning(f"Token expired for {payload_data['sub']}")
                return None

            return AgentToken(**payload_data)

        except Exception as e:
            logger.error(f"Token verification error: {e}")
            return None

    def check_permission(self, token: str, action: str) -> bool:
        """Check if token holder has permission for the given action."""
        claims = self.verify_token(token)
        if claims is None:
            return False
        return action in claims.permissions
