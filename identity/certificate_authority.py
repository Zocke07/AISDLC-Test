"""
ZT-AI-SDLC Certificate Authority

Short-lived X.509-like certificates for edge nodes,
backed by Ed25519 CA signing key.
"""

import logging
import hashlib
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from dataclasses import dataclass

from nacl.signing import SigningKey, VerifyKey
from nacl.encoding import HexEncoder

logger = logging.getLogger("zt-ai-sdlc.ca")


@dataclass
class NodeCertificate:
    """Simplified X.509-like certificate."""
    cert_id: str
    node_id: str
    public_key_hex: str        # Hex-encoded Ed25519 verify key
    issued_at: str
    expires_at: str
    issuer: str = "zt-ai-sdlc-ca"
    ca_signature_hex: str = ""  # Ed25519 sig by the CA
    revoked: bool = False
    revoked_at: Optional[str] = None
    revocation_reason: Optional[str] = None

    def is_valid(self) -> bool:
        if self.revoked:
            return False
        now = datetime.utcnow()
        return now < datetime.fromisoformat(self.expires_at)


class CertificateAuthority:
    """
    Simplified CA for ZT-AI-SDLC experiments.

    - Issues short-lived Ed25519 certificates to registered edge nodes
    - Maintains a certificate revocation list (CRL)
    - Signs every certificate with the CA's own Ed25519 key
    - Logs all operations immutably
    """

    def __init__(
        self,
        ca_name: str = "zt-ai-sdlc-ca",
        cert_ttl_hours: int = 24,
        ca_signing_key: Optional[SigningKey] = None,
    ):
        self.ca_name = ca_name
        self.cert_ttl_hours = cert_ttl_hours
        self._ca_sk = ca_signing_key or SigningKey.generate()
        self.ca_verify_key: VerifyKey = self._ca_sk.verify_key

        self.certificates: Dict[str, NodeCertificate] = {}
        self.revocation_list: List[str] = []
        self.audit_log: List[dict] = []
        self._cert_counter = 0

    # ── Certificate lifecycle ──────────────────────────────────

    def issue_certificate(
        self,
        node_id: str,
        public_key_hex: str,
        attestation: dict,
    ) -> Optional[NodeCertificate]:
        """Issue a CA-signed certificate after verifying attestation."""
        if not self._verify_attestation(attestation):
            self._log("DENY_CERT", node_id, "Attestation verification failed")
            return None

        if node_id in self.certificates and self.certificates[node_id].is_valid():
            self._log("DENY_CERT", node_id, "Node already has a valid certificate")
            return None

        self._cert_counter += 1
        now = datetime.utcnow()

        cert = NodeCertificate(
            cert_id=f"CERT-{self._cert_counter:04d}",
            node_id=node_id,
            public_key_hex=public_key_hex,
            issued_at=now.isoformat(),
            expires_at=(now + timedelta(hours=self.cert_ttl_hours)).isoformat(),
        )

        # CA signs the certificate payload
        cert_payload = (
            f"{cert.cert_id}:{cert.node_id}:{cert.public_key_hex}:"
            f"{cert.issued_at}:{cert.expires_at}"
        ).encode()
        sig = self._ca_sk.sign(cert_payload).signature
        cert.ca_signature_hex = sig.hex()

        self.certificates[node_id] = cert
        self._log("ISSUE_CERT", node_id, f"Certificate {cert.cert_id} issued")
        return cert

    def revoke_certificate(self, node_id: str, reason: str) -> bool:
        if node_id not in self.certificates:
            return False
        cert = self.certificates[node_id]
        cert.revoked = True
        cert.revoked_at = datetime.utcnow().isoformat()
        cert.revocation_reason = reason
        self.revocation_list.append(cert.cert_id)
        self._log("REVOKE_CERT", node_id, f"Revoked: {reason}")
        return True

    def verify_certificate(self, node_id: str) -> bool:
        """Check node has a valid, CA-signed, non-revoked certificate."""
        cert = self.certificates.get(node_id)
        if cert is None or not cert.is_valid():
            return False
        # Verify CA signature
        cert_payload = (
            f"{cert.cert_id}:{cert.node_id}:{cert.public_key_hex}:"
            f"{cert.issued_at}:{cert.expires_at}"
        ).encode()
        try:
            self.ca_verify_key.verify(
                cert_payload, bytes.fromhex(cert.ca_signature_hex)
            )
            return True
        except Exception:
            return False

    # ── Attestation ────────────────────────────────────────────

    def _verify_attestation(self, attestation: dict) -> bool:
        required = ["container_id", "image_hash", "resource_declaration"]
        return all(f in attestation for f in required)

    # ── Audit log ──────────────────────────────────────────────

    def _log(self, action: str, node_id: str, detail: str):
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "action": action,
            "node_id": node_id,
            "detail": detail,
            "ca": self.ca_name,
        }
        self.audit_log.append(entry)
        logger.info(f"CA [{action}] node={node_id}: {detail}")
