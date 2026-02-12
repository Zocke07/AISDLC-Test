# Workflow: Node Registration

## Overview

Governs how a new edge node joins the federated learning system.
Implements Zero-Trust principle: **no node is trusted by default**.

## Primary Agent

**Node Registrar Agent** (`node-registrar-agent`)

## Trigger

New node requests to join the federation.

## Prerequisites

- Node has generated its keypair
- Node can provide hardware attestation data
- Registration window is open (rate limiting not exceeded)

## Sequence

```
Step 1: Node → Registrar    : Registration request + attestation
Step 2: Registrar → PEP-1   : Evaluate node_registration policy
Step 3: PEP-1 → Policy      : Check NR-001 (attestation), NR-002 (rate limit),
                               NR-003 (unique identity)
Step 4: Policy → PEP-1      : ALLOW or DENY
Step 5: Registrar → CA      : Issue short-lived certificate (NR-004)
Step 6: CA → Registrar      : Certificate + node_id
Step 7: Registrar → Trust   : Initialize trust score (default: 0.6)
Step 8: Registrar → Audit   : Log registration event
Step 9: Registrar → Node    : Certificate + federation parameters
```

## Policy Checkpoints

| Step | Policy | Rule | Failure Action |
|------|--------|------|----------------|
| 3 | node_registration | NR-001 | Reject: invalid attestation |
| 3 | node_registration | NR-002 | Reject: rate limit exceeded |
| 3 | node_registration | NR-003 | Reject: duplicate identity |
| 5 | node_registration | NR-004 | Issue cert with 24h TTL |

## Trust Implications

- New node starts at trust score 0.6 (below full-participation threshold of 0.8)
- Node operates in **restricted** participation mode until trust is earned
- First 5 rounds are probationary — anomaly detection thresholds are tighter

## Failure Recovery

| Failure | Recovery |
|---------|----------|
| Attestation fails | Node must re-attest with valid hardware data |
| Rate limit hit | Wait for cooldown period (default: 60 seconds) |
| Duplicate ID | Node must generate new identity keypair |
| CA unavailable | Queue request; retry with exponential backoff |

## Audit Record

Every registration attempt (success or failure) is logged with:
- Timestamp, node identity, attestation hash, policy decision, reason
