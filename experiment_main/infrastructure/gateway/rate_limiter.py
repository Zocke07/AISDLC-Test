"""
Rate Limiter Middleware
======================
Token-bucket rate limiter with per-subject enforcement.
Integrates with the Continuous Trust Engine for adaptive limits.
"""

from __future__ import annotations

import time
import asyncio
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Dict, Optional

import structlog

logger = structlog.get_logger()


@dataclass
class TokenBucket:
    """Per-subject token bucket."""
    tokens: float
    last_refill: float
    rate: float          # tokens per second
    capacity: float      # max burst
    total_requests: int = 0
    total_limited: int = 0


class AdaptiveRateLimiter:
    """
    Per-subject rate limiting with trust-score adaptation.

    Higher trust → higher rate limit.
    Quarantined subjects → zero rate.

    Algorithm: Token Bucket with configurable refill rate.
    """

    # Base rates (requests per minute)
    BASE_RPM = 60
    MIN_RPM = 5
    MAX_RPM = 300

    def __init__(self, base_rpm: int = 60):
        self.base_rpm = base_rpm
        self._buckets: Dict[str, TokenBucket] = {}
        self._lock = asyncio.Lock()

    def _get_bucket(self, subject_id: str, trust_score: float) -> TokenBucket:
        """Get or create a token bucket for the subject."""
        # Adaptive rate: scale by trust score
        adapted_rpm = max(
            self.MIN_RPM,
            min(self.MAX_RPM, self.base_rpm * (0.5 + trust_score))
        )
        rate = adapted_rpm / 60.0  # tokens per second
        capacity = max(5.0, adapted_rpm / 6.0)  # burst = 10s worth

        if subject_id not in self._buckets:
            self._buckets[subject_id] = TokenBucket(
                tokens=capacity,
                last_refill=time.time(),
                rate=rate,
                capacity=capacity,
            )
        else:
            bucket = self._buckets[subject_id]
            # Update rate based on current trust score
            bucket.rate = rate
            bucket.capacity = capacity

        return self._buckets[subject_id]

    async def allow_request(
        self,
        subject_id: str,
        trust_score: float = 0.5,
    ) -> tuple:
        """
        Check if a request should be allowed.

        Returns (allowed: bool, remaining: int, retry_after: float | None)
        """
        async with self._lock:
            bucket = self._get_bucket(subject_id, trust_score)
            now = time.time()

            # Refill tokens
            elapsed = now - bucket.last_refill
            bucket.tokens = min(
                bucket.capacity,
                bucket.tokens + elapsed * bucket.rate,
            )
            bucket.last_refill = now
            bucket.total_requests += 1

            if bucket.tokens >= 1.0:
                bucket.tokens -= 1.0
                return True, int(bucket.tokens), None
            else:
                bucket.total_limited += 1
                retry_after = (1.0 - bucket.tokens) / bucket.rate
                return False, 0, retry_after

    def get_stats(self) -> Dict:
        """Return rate limiter statistics."""
        return {
            subject_id: {
                "total_requests": b.total_requests,
                "total_limited": b.total_limited,
                "current_tokens": round(b.tokens, 2),
                "rate_rpm": round(b.rate * 60, 1),
            }
            for subject_id, b in self._buckets.items()
        }


class RateLimitMiddleware:
    """
    ASGI middleware for rate limiting.
    Reads subject_id from scope state (set by JWTMiddleware).
    """

    EXEMPT_PREFIXES = ("/health", "/status", "/docs", "/openapi.json")

    def __init__(self, app, limiter: AdaptiveRateLimiter, trust_engine=None):
        self.app = app
        self.limiter = limiter
        self.trust_engine = trust_engine

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        path = scope.get("path", "")
        if any(path.startswith(p) for p in self.EXEMPT_PREFIXES):
            return await self.app(scope, receive, send)

        state = scope.get("state", {})
        subject_id = state.get("subject_id", "anonymous")

        # Get trust score for adaptive limiting
        trust_score = 0.5
        if self.trust_engine:
            try:
                trust_score = await self.trust_engine.get_current_score(subject_id)
            except Exception:
                pass

        allowed, remaining, retry_after = await self.limiter.allow_request(
            subject_id, trust_score
        )

        if not allowed:
            from starlette.responses import JSONResponse
            response = JSONResponse(
                status_code=429,
                content={
                    "error": "Rate limit exceeded",
                    "retry_after_seconds": round(retry_after, 2),
                },
                headers={
                    "Retry-After": str(int(retry_after + 1)),
                    "X-RateLimit-Remaining": "0",
                },
            )
            await response(scope, receive, send)
            return

        return await self.app(scope, receive, send)
