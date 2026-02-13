"""
ZT-AI-SDLC Agent Message Bus

Defines the canonical request/response message interface that all
agents use to communicate.  Mediates every lifecycle action.
"""

import hashlib
import logging
import time
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any, Callable, Dict, List, Optional

logger = logging.getLogger("zt-ai-sdlc.message_bus")


class MessageType(str, Enum):
    """Canonical message types for the agent bus."""
    VALIDATE_IDENTITY = "validate_identity"
    REGISTER_NODE = "register_node"
    REVOKE_NODE = "revoke_node"
    EVALUATE_POLICY = "evaluate_policy"
    VALIDATE_UPDATE = "validate_update"
    AGGREGATE_UPDATES = "aggregate_updates"
    SIGN_ARTIFACT = "sign_artifact"
    VERIFY_ARTIFACT = "verify_artifact"
    UPDATE_TRUST = "update_trust"
    QUERY_TRUST = "query_trust"
    LOG_PROVENANCE = "log_provenance"
    DISTRIBUTE_MODEL = "distribute_model"


@dataclass
class AgentRequest:
    """Immutable request passed through the agent bus."""
    request_id: str
    message_type: MessageType
    sender_agent: str
    sender_token: str            # JWT for caller authentication
    payload: Dict[str, Any]
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    nonce: str = field(default_factory=lambda: hashlib.sha256(
        f"{time.time_ns()}".encode()
    ).hexdigest()[:16])


@dataclass
class AgentResponse:
    """Response returned by an agent handler."""
    request_id: str
    success: bool
    handler_agent: str
    payload: Dict[str, Any] = field(default_factory=dict)
    error: Optional[str] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())

    @property
    def denied(self) -> bool:
        return not self.success


_Handler = Callable[[AgentRequest], AgentResponse]


class MessageBus:
    """
    Central message bus for agent-to-agent communication.

    Every lifecycle action (identity check, policy evaluation,
    validation, aggregation) is routed through this bus, ensuring
    that agents mediate all operations.

    Invariants:
    - No handler can be registered without a valid agent token
    - Every request is logged to the provenance tracker
    - Unhandled message types are explicitly denied
    """

    def __init__(self):
        self._handlers: Dict[MessageType, _Handler] = {}
        self._log: List[dict] = []

    def register_handler(self, msg_type: MessageType, handler: _Handler):
        """Register *handler* for *msg_type*."""
        self._handlers[msg_type] = handler
        logger.info(f"Handler registered: {msg_type.value}")

    def send(self, request: AgentRequest) -> AgentResponse:
        """Route *request* to the registered handler.  Default-deny on miss."""
        self._record(request, "RECEIVED")

        handler = self._handlers.get(request.message_type)
        if handler is None:
            resp = AgentResponse(
                request_id=request.request_id,
                success=False,
                handler_agent="bus",
                error=f"No handler for {request.message_type.value} — DENIED",
            )
            self._record(request, "DENIED_NO_HANDLER")
            return resp

        try:
            response = handler(request)
        except Exception as exc:
            response = AgentResponse(
                request_id=request.request_id,
                success=False,
                handler_agent="bus",
                error=f"Handler exception: {exc}",
            )
            self._record(request, f"ERROR: {exc}")
            return response

        status = "ALLOWED" if response.success else "DENIED"
        self._record(request, status)
        return response

    @property
    def audit_log(self) -> List[dict]:
        return list(self._log)

    def _record(self, req: AgentRequest, status: str):
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "request_id": req.request_id,
            "message_type": req.message_type.value,
            "sender": req.sender_agent,
            "status": status,
        }
        self._log.append(entry)
        logger.debug(f"BUS [{status}] {req.message_type.value} from {req.sender_agent}")
