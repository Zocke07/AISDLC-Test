"""
Baselines Package – Honest Technical Baselines
================================================

Exports three technically-implemented baselines for comparison
against the ZT-AISDLC framework:

A.  DirectInferenceBaseline   – No security controls at all
B.  StaticRBACBaseline        – Static RBAC + session auth + length-only validation
C.  RateLimitedGatewayBaseline – Token-bucket rate limiting + regex blocklist + API-key auth

These replace the former "NIST SSDF" and "Microsoft SDL" baselines,
which were process-framework interpretations rather than technically
implemented security controls, making them unfair strawman comparisons.
"""

from baselines.direct_inference import DirectInferenceBaseline
from baselines.rate_limited_gateway import RateLimitedGatewayBaseline
from baselines.static_rbac import StaticRBACBaseline

__all__ = [
    "DirectInferenceBaseline",
    "StaticRBACBaseline",
    "RateLimitedGatewayBaseline",
]
