"""
ZT-AI-SDLC Agent Authentication

Ed25519-signed JWT tokens with nonce + timestamp replay protection
and a simple revocation list.
"""

import json
import hashlib
import logging
import os
import time
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Set
from dataclasses import dataclass, field

from nacl.signing import SigningKey, VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import base64

logger = logging.getLogger("zt-ai-sdlc.agent_auth")

# ── Known agent roles ──────────────────────────────────────────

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
            "register_node", "revoke_certificate", "verify_attestation",
            "execute_validation_suite", "read_trust_scores",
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
    """Decoded JWT claims."""
    iss: str
    sub: str          # agent_id
    role: str
    permissions: list
    iat: str
    exp: str
    nonce: str        # per-token nonce for replay protection
    jti: str = ""     # JWT ID (token fingerprint)


class AgentAuthenticator:
    """
    Ed25519-signed JWT authentication for SDLC agents.

    Security properties:
    - Ed25519 asymmetric signatures (not HMAC)
    - Per-token nonce for replay protection
    - Timestamp-based expiry
    - Simple token revocation list
    """

    def __init__(
        self,
        signing_key: Optional[SigningKey] = None,
        verify_key: Optional[VerifyKey] = None,
        ttl_seconds: int = 3600,
        max_clock_skew_seconds: int = 30,
    ):
        # Generate CA keypair if not provided
        if signing_key is None:
            self._signing_key = SigningKey.generate()
        else:
            self._signing_key = signing_key
        self._verify_key = verify_key or self._signing_key.verify_key

        self.ttl_seconds = ttl_seconds
        self.max_clock_skew = max_clock_skew_seconds
        self.issued_tokens: Dict[str, AgentToken] = {}
        self._used_nonces: Set[str] = set()
        self._revoked_jtis: Set[str] = set()

    # ── Token issuance ─────────────────────────────────────────

    def issue_token(self, agent_id: str, role: str) -> Optional[str]:
        """Issue an Ed25519-signed JWT for an agent."""
        if role not in AGENT_ROLES:
            logger.error(f"Unknown role: {role}")
            return None
        if AGENT_ROLES[role]["agent_id"] != agent_id:
            logger.error(f"Agent {agent_id} does not match role {role}")
            return None

        now = datetime.utcnow()
        nonce = os.urandom(16).hex()
        jti = hashlib.sha256(f"{agent_id}:{nonce}:{now.isoformat()}".encode()).hexdigest()[:16]

        token_data = AgentToken(
            iss="zt-ai-sdlc-authority",
            sub=agent_id,
            role=role,
            permissions=AGENT_ROLES[role]["permissions"],
            iat=now.isoformat(),
            exp=(now + timedelta(seconds=self.ttl_seconds)).isoformat(),
            nonce=nonce,
            jti=jti,
        )

        header = base64.urlsafe_b64encode(
            json.dumps({"alg": "Ed25519", "typ": "JWT"}).encode()
        ).decode().rstrip("=")

        payload = base64.urlsafe_b64encode(
            json.dumps({
                "iss": token_data.iss,
                "sub": token_data.sub,
                "role": token_data.role,
                "permissions": token_data.permissions,
                "iat": token_data.iat,
                "exp": token_data.exp,
                "nonce": token_data.nonce,
                "jti": token_data.jti,
            }).encode()
        ).decode().rstrip("=")

        # Ed25519 signature over header.payload
        sig_input = f"{header}.{payload}".encode()
        signature = self._signing_key.sign(sig_input).signature
        sig_b64 = base64.urlsafe_b64encode(signature).decode().rstrip("=")

        token = f"{header}.{payload}.{sig_b64}"
        self.issued_tokens[agent_id] = token_data
        logger.info(f"Issued Ed25519 JWT for agent {agent_id} (role={role}, jti={jti})")
        return token

    # ── Token verification ─────────────────────────────────────

    def verify_token(self, token: str, consume_nonce: bool = True) -> Optional[AgentToken]:
        """Verify Ed25519 signature, expiry, nonce freshness, revocation.
        
        Args:
            token: The JWT string.
            consume_nonce: If True, marks the nonce as used (one-time check).
                           Set to False for repeated verification of the same token.
        """
        try:
            parts = token.split(".")
            if len(parts) != 3:
                return None

            header_b64, payload_b64, sig_b64 = parts

            # 1. Verify Ed25519 signature
            sig_input = f"{header_b64}.{payload_b64}".encode()
            # Restore base64 padding
            sig_bytes = base64.urlsafe_b64decode(sig_b64 + "==")
            try:
                self._verify_key.verify(sig_input, sig_bytes)
            except BadSignatureError:
                logger.warning("JWT Ed25519 signature verification failed")
                return None

            # 2. Decode payload
            payload_data = json.loads(
                base64.urlsafe_b64decode(payload_b64 + "==")
            )

            # 3. Check expiry (with clock-skew tolerance)
            exp = datetime.fromisoformat(payload_data["exp"])
            now = datetime.utcnow()
            if now > exp + timedelta(seconds=self.max_clock_skew):
                logger.warning(f"Token expired for {payload_data['sub']}")
                return None

            # 4. Nonce replay protection
            nonce = payload_data.get("nonce", "")
            if consume_nonce:
                if nonce in self._used_nonces:
                    logger.warning(f"Nonce replay detected for {payload_data['sub']}")
                    return None
                self._used_nonces.add(nonce)

            # 5. Check revocation list
            jti = payload_data.get("jti", "")
            if jti in self._revoked_jtis:
                logger.warning(f"Revoked token used: jti={jti}")
                return None

            return AgentToken(**payload_data)

        except Exception as e:
            logger.error(f"Token verification error: {e}")
            return None

    def check_permission(self, token: str, action: str) -> bool:
        """Check if token holder has permission for *action*."""
        claims = self.verify_token(token, consume_nonce=False)
        if claims is None:
            return False
        return action in claims.permissions

    # ── Revocation ─────────────────────────────────────────────

    def revoke_token(self, jti: str):
        """Add a token ID to the revocation list."""
        self._revoked_jtis.add(jti)
        logger.info(f"Revoked token jti={jti}")

    def revoke_agent(self, agent_id: str):
        """Revoke most-recently issued token for an agent."""
        token_data = self.issued_tokens.get(agent_id)
        if token_data:
            self._revoked_jtis.add(token_data.jti)
            logger.info(f"Revoked all tokens for agent {agent_id}")

    @property
    def revocation_list(self) -> Set[str]:
        return set(self._revoked_jtis)
