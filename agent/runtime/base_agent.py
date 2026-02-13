"""
ZT-AI-SDLC Base Agent

Abstract base for all executable agents.  Every concrete agent must:
 1. Validate its own JWT identity on construction
 2. Enforce declared permissions before handling requests
 3. Log every action to the provenance tracker
"""

import logging
from abc import ABC, abstractmethod
from typing import Optional

from identity.agent_auth import AgentAuthenticator, AgentToken
from traceability.provenance_tracker import ProvenanceTracker
from agent.runtime.message_bus import AgentRequest, AgentResponse

logger = logging.getLogger("zt-ai-sdlc.agent")


class BaseAgent(ABC):
    """Abstract runtime agent with built-in JWT + permission enforcement."""

    def __init__(
        self,
        agent_id: str,
        role: str,
        authenticator: AgentAuthenticator,
        provenance: Optional[ProvenanceTracker] = None,
    ):
        self.agent_id = agent_id
        self.role = role
        self._authenticator = authenticator
        self._provenance = provenance

        # Issue and verify own token at construction time
        self._token: Optional[str] = authenticator.issue_token(agent_id, role)
        if self._token is None:
            raise RuntimeError(
                f"Agent {agent_id} failed to obtain JWT — cannot start"
            )
        # Verify without consuming the nonce (token is reused for requests)
        claims = authenticator.verify_token(self._token, consume_nonce=False)
        if claims is None:
            raise RuntimeError(
                f"Agent {agent_id} JWT verification failed at startup"
            )
        self._claims: AgentToken = claims
        logger.info(f"Agent {agent_id} (role={role}) started, JWT valid")

    # ── Request handling ───────────────────────────────────────

    def handle(self, request: AgentRequest) -> AgentResponse:
        """
        Top-level handler: authenticate caller, check permissions, delegate.

        Returns an explicit DENY response if any gate fails.
        """
        # 1. Verify caller's JWT (don't consume nonce — tokens are reused)
        caller_claims = self._authenticator.verify_token(
            request.sender_token, consume_nonce=False
        )
        if caller_claims is None:
            self._log_action(request, "DENY", "Invalid or expired caller JWT")
            return AgentResponse(
                request_id=request.request_id,
                success=False,
                handler_agent=self.agent_id,
                error="Caller JWT verification failed",
            )

        # 2. Check that the caller has the needed permission
        required = self._required_permission(request)
        if required and required not in caller_claims.permissions:
            self._log_action(
                request, "DENY",
                f"Caller {caller_claims.sub} lacks permission '{required}'"
            )
            return AgentResponse(
                request_id=request.request_id,
                success=False,
                handler_agent=self.agent_id,
                error=f"Permission denied: requires '{required}'",
            )

        # 3. Delegate to the concrete implementation
        response = self._process(request)

        # 4. Log
        status = "ALLOW" if response.success else "DENY"
        self._log_action(request, status, response.error or "OK")
        return response

    # ── Abstract interface ─────────────────────────────────────

    @abstractmethod
    def _process(self, request: AgentRequest) -> AgentResponse:
        """Concrete agent logic — override in subclass."""
        ...

    def _required_permission(self, request: AgentRequest) -> Optional[str]:
        """Return the permission string needed for *request*, or None."""
        return None  # subclasses override selectively

    # ── Provenance / logging ───────────────────────────────────

    def _log_action(self, request: AgentRequest, decision: str, detail: str):
        if self._provenance:
            self._provenance.record_event(
                artifact_id=request.request_id,
                event_type=f"agent_{request.message_type.value}",
                actor_id=self.agent_id,
                actor_type="agent",
                content_hash="",
                metadata={
                    "decision": decision,
                    "detail": detail,
                    "caller": request.sender_agent,
                },
            )
        logger.info(
            f"[{self.agent_id}] {decision} {request.message_type.value} "
            f"from {request.sender_agent}: {detail}"
        )

    @property
    def token(self) -> str:
        """Return this agent's own JWT (for sending requests)."""
        return self._token
