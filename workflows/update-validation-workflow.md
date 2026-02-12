# Workflow: Update Validation (6-Gate Pipeline)

## Overview

Detailed specification of the 6-gate validation pipeline that every
model update must pass before being accepted for aggregation.

## Primary Agent

**Model Validator Agent** (`model-validator-agent`)

## Gate-by-Gate Specification

### Gate 1: Identity Verification

**Policy**: `node_registration.yaml` (NR-003, NR-004)

| Check | Description | Failure Action |
|-------|-------------|----------------|
| Certificate exists | Node has a valid, non-revoked certificate | REJECT |
| Certificate not expired | TTL has not elapsed | REJECT |
| Node ID matches | Update's node_id matches certificate holder | REJECT |

### Gate 2: Freshness Check

**Policy**: `update_validation.yaml` (UV-002)

| Check | Description | Failure Action |
|-------|-------------|----------------|
| Nonce valid | Nonce has not been seen before in this round | REJECT (replay) |
| Timestamp current | Timestamp within acceptable window (±30s) | REJECT (stale) |
| Round number matches | Update claims correct current round | REJECT |

### Gate 3: Signature Verification

**Policy**: `artifact_integrity.yaml` (AI-001, AI-002)

| Check | Description | Failure Action |
|-------|-------------|----------------|
| Signature present | Update has HMAC-SHA256 signature | REJECT |
| Signature valid | Re-compute HMAC and compare | REJECT (tampered) |
| Content hash matches | SHA-256 of weights matches claimed hash | REJECT |

### Gate 4: Statistical Bounds

**Policy**: `update_validation.yaml` (UV-004)

| Check | Parameter | Failure Action |
|-------|-----------|----------------|
| Magnitude check | ‖update‖ < μ + 3σ of historical norms | REJECT (scaled) |
| Direction check | cosine_sim(update, global_direction) > 0.1 | REJECT (adversarial) |

### Gate 5: Behavioral Consistency

**Policy**: `update_validation.yaml` (UV-005)

| Check | Parameter | Failure Action |
|-------|-----------|----------------|
| KL divergence | KL(current ‖ historical) < 2.0 | REJECT (anomalous) |
| History window | Compare against last 5 updates from this node | REJECT |

### Gate 6: Poison Detection

**Policy**: `update_validation.yaml` (UV-006)

| Check | Description | Failure Action |
|-------|-------------|----------------|
| Activation pattern | Check for known poison signatures | REJECT |
| Gradient distribution | Statistical test on gradient distribution | REJECT |

## Fail-Fast Behavior

```
Gate 1 FAIL → STOP → REJECT
Gate 1 PASS → Gate 2
Gate 2 FAIL → STOP → REJECT
Gate 2 PASS → Gate 3
Gate 3 FAIL → STOP → REJECT
Gate 3 PASS → Gate 4
Gate 4 FAIL → STOP → REJECT
Gate 4 PASS → Gate 5
Gate 5 FAIL → STOP → REJECT
Gate 5 PASS → Gate 6
Gate 6 FAIL → STOP → REJECT
Gate 6 PASS → ACCEPT
```

## Metrics Collected

Per gate, per node, per round:
- Pass/fail status
- Evaluation time (ms)
- Specific metric values (cosine sim, KL div, magnitude)
- Failure reason (if failed)

## Comparison to Baseline

The baseline (standard FedAvg) has **none** of these gates.
All updates are accepted regardless of content — the fundamental
vulnerability that ZT-AI-SDLC addresses.
