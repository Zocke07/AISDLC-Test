# Traceability Module

Implements artifact provenance tracking and integrity chain validation
for the ZT-AI-SDLC framework.

## Purpose

Ensures **every model artifact** has a verifiable provenance chain from
creation through aggregation to deployment. This is a core Zero-Trust
requirement: artifacts without complete provenance chains are rejected.

## Components

| File | Description |
|------|-------------|
| `provenance_tracker.py` | Records artifact lifecycle events with hash chains |
| `chain_validator.py` | Validates provenance chain integrity end-to-end |

## Provenance Chain Structure

```
[Node Training] → [Update Signing] → [Gate Validation] → [Aggregation] → [Model Signing] → [Deployment]
     ↓                  ↓                   ↓                  ↓                ↓               ↓
  hash_0 ──────→ hash_1 ──────→ hash_2 ──────→ hash_3 ──────→ hash_4 ────→ hash_5
```

Each link in the chain includes:
- Content hash (SHA-256)
- Previous hash (chain link)
- Timestamp
- Actor (agent/node ID)
- Action type
- Signature (HMAC-SHA256)
