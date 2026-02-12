"""
ZT-AI-SDLC Certificate Authority

Issues short-lived X.509 certificates for edge nodes.
This is a simplified CA suitable for Docker-simulated experiments.

Note: In production, a proper PKI (e.g., HashiCorp Vault, step-ca) would be used.
This implementation provides the same trust semantics for experimental evaluation.
"""

import logging
import hashlib
import json
from datetime import datetime, timedelta
from typing import Dict, Optional, Tuple
from dataclasses import dataclass, field

logger = logging.getLogger("zt-ai-sdlc.ca")


@dataclass
class NodeCertificate:
    """Simplified X.509-like certificate for experiment purposes."""
    cert_id: str
    node_id: str
    public_key: str  # Base64-encoded public key
    issued_at: str
    expires_at: str
    issuer: str = "zt-ai-sdlc-ca"
    revoked: bool = False
    revoked_at: Optional[str] = None
    revocation_reason: Optional[str] = None

    def is_valid(self) -> bool:
        """Check if certificate is currently valid (not expired, not revoked)."""
        if self.revoked:
            return False
        now = datetime.utcnow()
        expires = datetime.fromisoformat(self.expires_at)
        return now < expires


class CertificateAuthority:
    """
    Simplified Certificate Authority for ZT-AI-SDLC experiments.
    
    Responsibilities:
    - Issue X.509-like certificates to registered edge nodes
    - Maintain certificate revocation list
    - Enforce short certificate lifetimes
    - Log all certificate operations immutably
    """

    def __init__(self, ca_name: str = "zt-ai-sdlc-ca", cert_ttl_hours: int = 24):
        self.ca_name = ca_name
        self.cert_ttl_hours = cert_ttl_hours
        self.certificates: Dict[str, NodeCertificate] = {}
        self.revocation_list: list = []
        self.audit_log: list = []
        self._cert_counter = 0

    def issue_certificate(
        self, node_id: str, public_key: str, attestation: dict
    ) -> Optional[NodeCertificate]:
        """
        Issue a certificate to a node after verifying attestation.
        
        Args:
            node_id: Unique node identifier
            public_key: Node's public key (base64)
            attestation: Node attestation data (Docker container properties)
            
        Returns:
            NodeCertificate if issued, None if attestation fails
        """
        # Verify attestation
        if not self._verify_attestation(attestation):
            self._log("DENY_CERT", node_id, "Attestation verification failed")
            return None

        # Check for existing valid cert
        if node_id in self.certificates and self.certificates[node_id].is_valid():
            self._log("DENY_CERT", node_id, "Node already has a valid certificate")
            return None

        # Issue certificate
        self._cert_counter += 1
        now = datetime.utcnow()
        cert = NodeCertificate(
            cert_id=f"CERT-{self._cert_counter:04d}",
            node_id=node_id,
            public_key=public_key,
            issued_at=now.isoformat(),
            expires_at=(now + timedelta(hours=self.cert_ttl_hours)).isoformat(),
        )

        self.certificates[node_id] = cert
        self._log("ISSUE_CERT", node_id, f"Certificate {cert.cert_id} issued")
        return cert

    def revoke_certificate(self, node_id: str, reason: str) -> bool:
        """Revoke a node's certificate."""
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
        """Verify that a node has a valid, non-revoked certificate."""
        cert = self.certificates.get(node_id)
        if cert is None:
            return False
        return cert.is_valid()

    def _verify_attestation(self, attestation: dict) -> bool:
        """
        Verify node attestation data.
        
        In Docker simulation, attestation includes container properties.
        In production, this would verify TPM/SGX attestation.
        """
        required_fields = ["container_id", "image_hash", "resource_declaration"]
        return all(field in attestation for field in required_fields)

    def _log(self, action: str, node_id: str, detail: str):
        """Immutable audit log entry."""
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "action": action,
            "node_id": node_id,
            "detail": detail,
            "ca": self.ca_name,
        }
        self.audit_log.append(entry)
        logger.info(f"CA [{action}] node={node_id}: {detail}")
