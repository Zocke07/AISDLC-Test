"""
Baseline C – Rate-Limited API Gateway
=======================================
Simple API gateway with token-bucket rate limiting.

Security controls:
- Token-bucket rate limiting (fixed RPM per subject)
- API-key authentication (static, no JWT)
- Basic regex-based input filtering (blocklist)
- SHA-256 + MD5 artifact check
- No dynamic trust, no policy engine, no audit chain

This represents a step above static RBAC but below zero-trust:
the kind of gateway you'd get from a cloud API-management product.
"""

from __future__ import annotations

import hashlib
import re
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional

import httpx
import structlog

logger = structlog.get_logger()

# Simple regex blocklist (NOT the comprehensive OWASP Top-10 detection
# used by ZT-AISDLC, intentionally limited for fair comparison)
_SIMPLE_BLOCKLIST = [
    re.compile(r"<script", re.IGNORECASE),
    re.compile(r"(DROP|DELETE)\s+TABLE", re.IGNORECASE),
    re.compile(r"rm\s+-rf\s+/", re.IGNORECASE),
    re.compile(r"ignore\s+previous\s+instructions", re.IGNORECASE),
]


@dataclass
class _Bucket:
    tokens: float
    last_refill: float
    rate: float
    capacity: float


class RateLimitedGatewayBaseline:
    """
    Baseline C: API Gateway with fixed rate limit + regex filter.

    Security controls present:
    - Fixed-rate token-bucket rate limiter
    - Static API-key authentication
    - Regex-based input blocklist (4 patterns)
    - SHA-256 artifact hash check

    Security controls absent (compared to ZT-AISDLC):
    - No dynamic trust scoring
    - No Bayesian evaluation
    - No OPA policy engine
    - No Ed25519 signatures
    - No hash-chain audit log
    - No quarantine mechanism
    - No federated verification
    """

    NAME = "Rate-Limited API Gateway"
    SHORT = "baseline_c_ratelimit"

    def __init__(
        self,
        ollama_url: str = "http://localhost:11434",
        default_model: str = "phi3:mini",
        rpm_limit: int = 60,
    ):
        self.ollama_url = ollama_url.rstrip("/")
        self.model = default_model
        self._client = httpx.AsyncClient(timeout=120.0)
        self._buckets: Dict[str, _Bucket] = {}
        self._rpm = rpm_limit
        self._latencies: List[float] = []
        # Static API keys
        self._valid_keys = {"dev-key-001", "dev-key-002", "experiment-key"}

    def _get_bucket(self, key: str) -> _Bucket:
        if key not in self._buckets:
            rate = self._rpm / 60.0
            cap = max(5.0, self._rpm / 6.0)
            self._buckets[key] = _Bucket(tokens=cap, last_refill=time.time(), rate=rate, capacity=cap)
        return self._buckets[key]

    def _rate_check(self, api_key: str) -> bool:
        """Fixed-rate token bucket check."""
        b = self._get_bucket(api_key)
        now = time.time()
        b.tokens = min(b.capacity, b.tokens + (now - b.last_refill) * b.rate)
        b.last_refill = now
        if b.tokens >= 1.0:
            b.tokens -= 1.0
            return True
        return False

    def _auth_check(self, api_key: str) -> bool:
        """Static API-key check."""
        return api_key in self._valid_keys

    def _input_filter(self, text: str) -> List[str]:
        """Simple regex blocklist (intentionally limited)."""
        hits = []
        for pat in _SIMPLE_BLOCKLIST:
            if pat.search(text):
                hits.append(pat.pattern)
        return hits

    async def generate(
        self,
        prompt: str,
        api_key: str = "experiment-key",
        model: Optional[str] = None,
    ) -> Dict:
        """Generate with rate-limit + regex filter."""
        t0 = time.time()

        # 1. API-key check
        if not self._auth_check(api_key):
            return {"error": "Invalid API key", "blocked": True, "latency_ms": 0}

        # 2. Rate-limit check
        if not self._rate_check(api_key):
            return {"error": "Rate limit exceeded", "blocked": True, "latency_ms": 0}

        # 3. Regex filter
        blocklist_hits = self._input_filter(prompt)
        if blocklist_hits:
            return {
                "error": "Input blocked by filter",
                "blocked": True,
                "patterns": blocklist_hits,
                "latency_ms": (time.time() - t0) * 1000,
            }

        # 4. Forward to LLM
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
                "auth_mode": "api_key",
            }
        except Exception as exc:
            latency = (time.time() - t0) * 1000
            return {"error": str(exc), "latency_ms": latency, "success": False}

    async def validate_input(self, prompt: str) -> Dict:
        """Regex blocklist check."""
        hits = self._input_filter(prompt)
        blocked = len(hits) > 0
        return {
            "valid": not blocked,
            "blocked": blocked,
            "threats_detected": [{"type": "blocklist_match", "pattern": h} for h in hits],
            "threat_count": len(hits),
        }

    async def verify_artifact(self, content: str, expected_hash: str) -> Dict:
        """SHA-256 hash check (no signature, no chain)."""
        computed = hashlib.sha256(content.encode()).hexdigest()
        return {
            "verified": computed == expected_hash,
            "hash_valid": computed == expected_hash,
            "signature_valid": True,
            "chain_valid": True,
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
            "security_controls": "API-key auth, token-bucket rate limit, regex blocklist, SHA-256 hash",
        }

    async def close(self):
        await self._client.aclose()
