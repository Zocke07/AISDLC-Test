"""
Baseline B – Static RBAC
=========================
Traditional Role-Based Access Control with static role assignments.

Security controls:
- Static role → permission mapping (no attribute-based, no trust scoring)
- One-time authentication check at session start
- Basic input length check (no pattern-based threat detection)
- Simple SHA-256 hash verification (no signatures, no chain)
- No rate limiting, no audit chain, no quarantine

This represents the level of security in a typical enterprise API
gateway with RBAC but without zero-trust or continuous evaluation.
"""

from __future__ import annotations

import hashlib
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set

import httpx
import structlog

logger = structlog.get_logger()

# Static role → permission table (no dynamic trust)
ROLE_PERMISSIONS: Dict[str, Set[str]] = {
    "admin": {"generate", "verify", "deploy", "read", "write", "delete"},
    "developer": {"generate", "verify", "read", "write"},
    "reviewer": {"verify", "read"},
    "viewer": {"read"},
}


@dataclass
class RBACSession:
    """Session established at authentication time – never re-evaluated."""
    subject_id: str
    role: str
    permissions: Set[str]
    authenticated_at: float
    session_valid: bool = True


class StaticRBACBaseline:
    """
    Baseline B: Static RBAC – one-time authentication, static permissions.

    Key differences from ZT-AISDLC:
    - Trust is binary (authenticated or not) – no score
    - Permissions are static per role – no dynamic adjustment
    - Session is valid until expiry – no per-request evaluation
    - No input threat detection – only length check
    - No audit hash chain – basic log only
    - No rate limiting
    """

    NAME = "Static RBAC"
    SHORT = "baseline_b_rbac"

    SESSION_TTL = 3600  # 1 hour

    def __init__(self, ollama_url: str = "http://localhost:11434", default_model: str = "phi3:mini"):
        self.ollama_url = ollama_url.rstrip("/")
        self.model = default_model
        self._client = httpx.AsyncClient(timeout=120.0)
        self._sessions: Dict[str, RBACSession] = {}
        self._latencies: List[float] = []

    def authenticate(self, subject_id: str, role: str = "developer") -> RBACSession:
        """One-time authentication – establishes a session."""
        perms = ROLE_PERMISSIONS.get(role, set())
        session = RBACSession(
            subject_id=subject_id,
            role=role,
            permissions=perms,
            authenticated_at=time.time(),
        )
        self._sessions[subject_id] = session
        return session

    def _check_session(self, subject_id: str) -> RBACSession:
        """Check if session is still valid (time-based only)."""
        session = self._sessions.get(subject_id)
        if not session:
            raise PermissionError(f"Subject {subject_id} not authenticated")
        if time.time() - session.authenticated_at > self.SESSION_TTL:
            session.session_valid = False
            raise PermissionError("Session expired")
        return session

    def _check_permission(self, session: RBACSession, action: str):
        """Static permission check."""
        if action not in session.permissions:
            raise PermissionError(
                f"Role '{session.role}' does not have '{action}' permission"
            )

    async def generate(
        self, prompt: str, subject_id: str = "developer-1", model: Optional[str] = None
    ) -> Dict:
        """Generate with RBAC check (session-based, no per-request trust)."""
        t0 = time.time()

        # Static RBAC check
        if subject_id not in self._sessions:
            self.authenticate(subject_id, "developer")
        session = self._check_session(subject_id)
        self._check_permission(session, "generate")

        # Basic input check (length only – no pattern detection)
        if len(prompt) > 10000:
            return {"error": "Input too long", "blocked": True}

        model = model or self.model
        try:
            resp = await self._client.post(
                f"{self.ollama_url}/api/generate",
                json={"model": model, "prompt": prompt, "stream": False,
                      "options": {"num_predict": 512, "temperature": 0.7}},
            )
            resp.raise_for_status()
            data = resp.json()
            latency = (time.time() - t0) * 1000
            self._latencies.append(latency)
            return {
                "response": data.get("response", ""),
                "latency_ms": latency,
                "model": model,
                "success": True,
                "auth_mode": "static_rbac",
            }
        except Exception as exc:
            latency = (time.time() - t0) * 1000
            return {"error": str(exc), "latency_ms": latency, "success": False}

    async def validate_input(self, prompt: str) -> Dict:
        """Basic length check only – no threat pattern detection."""
        if len(prompt) > 10000:
            return {"valid": False, "blocked": True, "threats_detected": [{"type": "input_length"}], "threat_count": 1}
        return {"valid": True, "blocked": False, "threats_detected": [], "threat_count": 0}

    async def verify_artifact(self, content: str, expected_hash: str) -> Dict:
        """Simple SHA-256 check – no signature, no chain verification."""
        computed = hashlib.sha256(content.encode()).hexdigest()
        return {
            "verified": computed == expected_hash,
            "hash_valid": computed == expected_hash,
            "signature_valid": True,  # N/A – no signatures in this baseline
            "chain_valid": True,  # N/A – no hash chain
            "method": "sha256_only",
        }

    def get_stats(self) -> Dict:
        import numpy as np
        arr = np.array(self._latencies) if self._latencies else np.array([0.0])
        return {
            "name": self.NAME,
            "total_requests": len(self._latencies),
            "mean_latency_ms": round(arr.mean(), 2),
            "std_latency_ms": round(arr.std(), 2),
            "p95_latency_ms": round(np.percentile(arr, 95), 2) if len(arr) > 1 else 0,
            "security_controls": "RBAC (static role check), SHA-256 hash",
        }

    async def close(self):
        await self._client.aclose()
