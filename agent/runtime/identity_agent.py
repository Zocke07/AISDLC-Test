"""
IdentityAgent — mediates all identity operations.

Responsible for:
- Node registration (certificate issuance)
- Node deregistration / revocation
- Certificate verification
"""

import logging
from typing import Optional

from agent.runtime.base_agent import BaseAgent
from agent.runtime.message_bus import AgentRequest, AgentResponse, MessageType
from identity.agent_auth import AgentAuthenticator
from identity.certificate_authority import CertificateAuthority
from identity.key_manager import KeyManager
from traceability.provenance_tracker import ProvenanceTracker
from nacl.encoding import HexEncoder

logger = logging.getLogger("zt-ai-sdlc.agent.identity")


class IdentityAgent(BaseAgent):
    """
    Mediates node registration, certificate issuance/revocation,
    and identity verification.
    """

    def __init__(
        self,
        authenticator: AgentAuthenticator,
        ca: CertificateAuthority,
        key_manager: KeyManager,
        provenance: Optional[ProvenanceTracker] = None,
    ):
        super().__init__(
            agent_id="node-registrar",
            role="registrar",
            authenticator=authenticator,
            provenance=provenance,
        )
        self._ca = ca
        self._km = key_manager

    def _required_permission(self, request: AgentRequest) -> Optional[str]:
        perm_map = {
            MessageType.REGISTER_NODE: "register_node",
            MessageType.REVOKE_NODE: "revoke_certificate",
            MessageType.VALIDATE_IDENTITY: "verify_attestation",
        }
        return perm_map.get(request.message_type)

    def _process(self, request: AgentRequest) -> AgentResponse:
        if request.message_type == MessageType.REGISTER_NODE:
            return self._register(request)
        if request.message_type == MessageType.REVOKE_NODE:
            return self._revoke(request)
        if request.message_type == MessageType.VALIDATE_IDENTITY:
            return self._validate(request)
        return AgentResponse(
            request_id=request.request_id,
            success=False,
            handler_agent=self.agent_id,
            error=f"Unsupported message type: {request.message_type}",
        )

    # ── Handlers ───────────────────────────────────────────────

    def _register(self, req: AgentRequest) -> AgentResponse:
        node_id = req.payload.get("node_id")
        attestation = req.payload.get("attestation", {})

        # Generate Ed25519 keypair for the node
        sk, vk = self._km.generate_keypair(node_id)
        pk_hex = vk.encode(encoder=HexEncoder).decode()

        cert = self._ca.issue_certificate(node_id, pk_hex, attestation)
        if cert is None:
            return AgentResponse(
                request_id=req.request_id,
                success=False,
                handler_agent=self.agent_id,
                error=f"Certificate issuance failed for {node_id}",
            )
        return AgentResponse(
            request_id=req.request_id,
            success=True,
            handler_agent=self.agent_id,
            payload={
                "cert_id": cert.cert_id,
                "node_id": node_id,
                "public_key_hex": pk_hex,
                "expires_at": cert.expires_at,
            },
        )

    def _revoke(self, req: AgentRequest) -> AgentResponse:
        node_id = req.payload.get("node_id")
        reason = req.payload.get("reason", "unspecified")
        ok = self._ca.revoke_certificate(node_id, reason)
        return AgentResponse(
            request_id=req.request_id,
            success=ok,
            handler_agent=self.agent_id,
            payload={"node_id": node_id, "revoked": ok},
            error=None if ok else f"No certificate for {node_id}",
        )

    def _validate(self, req: AgentRequest) -> AgentResponse:
        node_id = req.payload.get("node_id")
        valid = self._ca.verify_certificate(node_id)
        return AgentResponse(
            request_id=req.request_id,
            success=valid,
            handler_agent=self.agent_id,
            payload={"node_id": node_id, "identity_valid": valid},
            error=None if valid else f"Identity verification failed for {node_id}",
        )
