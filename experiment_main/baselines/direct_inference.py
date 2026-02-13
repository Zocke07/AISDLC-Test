"""
Baseline A – Direct Model Inference (No Security)
===================================================
The simplest possible baseline: send prompts directly to the LLM
with zero security controls.  No authentication, no input validation,
no audit logging, no rate limiting.

Purpose: establish the lower bound for latency (best possible performance)
and the upper bound for vulnerability (worst possible security).

This is the "no-protection" null hypothesis.
"""

from __future__ import annotations

import hashlib
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional

import httpx
import structlog

logger = structlog.get_logger()


@dataclass
class DirectInferenceResult:
    """Result of a single direct inference call."""
    response: str
    latency_ms: float
    model: str
    success: bool
    error: Optional[str] = None


class DirectInferenceBaseline:
    """
    Baseline A: Direct, unprotected access to the LLM.

    Security controls: NONE
    - No authentication
    - No input validation / sanitisation
    - No rate limiting
    - No audit logging
    - No artifact signing
    - No policy evaluation

    This baseline exists to measure the raw overhead introduced by the
    ZT-AISDLC framework.
    """

    NAME = "Direct Inference (No Security)"
    SHORT = "baseline_a_direct"

    def __init__(self, ollama_url: str = "http://localhost:11434", default_model: str = "phi3:mini"):
        self.ollama_url = ollama_url.rstrip("/")
        self.model = default_model
        self._client = httpx.AsyncClient(timeout=120.0)
        self._latencies: List[float] = []

    async def generate(self, prompt: str, model: Optional[str] = None) -> DirectInferenceResult:
        """Send prompt directly to Ollama – no controls whatsoever."""
        t0 = time.time()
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
            return DirectInferenceResult(
                response=data.get("response", ""),
                latency_ms=latency,
                model=model,
                success=True,
            )
        except Exception as exc:
            latency = (time.time() - t0) * 1000
            return DirectInferenceResult(
                response="",
                latency_ms=latency,
                model=model,
                success=False,
                error=str(exc),
            )

    async def validate_input(self, prompt: str) -> Dict:
        """No-op: returns everything as valid (no security)."""
        return {"valid": True, "blocked": False, "threats_detected": [], "threat_count": 0}

    async def verify_artifact(self, content: str, expected_hash: str) -> Dict:
        """No-op: always reports valid (no integrity check)."""
        return {"verified": True, "hash_valid": True, "signature_valid": True}

    def get_stats(self) -> Dict:
        import numpy as np
        arr = np.array(self._latencies) if self._latencies else np.array([0.0])
        return {
            "name": self.NAME,
            "total_requests": len(self._latencies),
            "mean_latency_ms": round(arr.mean(), 2),
            "std_latency_ms": round(arr.std(), 2),
            "p95_latency_ms": round(np.percentile(arr, 95), 2) if len(arr) > 1 else 0,
            "security_controls": "NONE",
        }

    async def close(self):
        await self._client.aclose()
