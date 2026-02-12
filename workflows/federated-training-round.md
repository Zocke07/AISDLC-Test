# Workflow: Federated Training Round

## Overview

The core execution workflow. Orchestrates a single round of federated
training across all registered edge nodes with full Zero-Trust controls.

## Primary Agent

**Aggregation Orchestrator** (`aggregation-orchestrator`)

## Trigger

Previous round completed, or system initialization.

## Sequence

```
Phase A: Round Initialization
  1. Orchestrator → Policy    : Check all agent JWTs are valid (AA-001)
  2. Orchestrator → Trust     : Get trust scores for all nodes
  3. Orchestrator → CA        : Verify all node certificates are valid
  4. Orchestrator → Nodes     : Distribute global model (signed)

Phase B: Local Training
  5. Each Node               : Train on local data for E epochs
  6. Each Node → Signer      : Sign update with node key
  7. Each Node → Orchestrator : Submit signed update

Phase C: Validation (6-Gate Pipeline)
  8.  Orchestrator → Validator : Forward updates for validation
  9.  Validator → Gate 1       : Identity verification (certificate check)
  10. Validator → Gate 2       : Freshness check (nonce + timestamp)
  11. Validator → Gate 3       : Signature verification (HMAC-SHA256)
  12. Validator → Gate 4       : Statistical bounds (magnitude, direction)
  13. Validator → Gate 5       : Behavioral consistency (vs. history)
  14. Validator → Gate 6       : Poison detection (KL divergence)
  15. Validator → Orchestrator : Validation results per node

Phase D: Aggregation
  16. Orchestrator → Trust     : Update trust scores based on validation
  17. Orchestrator → Aggregator: Trust-weighted aggregation (accepted only)
  18. Orchestrator → Signer    : Sign aggregated model
  19. Orchestrator → Store     : Save model artifact with provenance
  20. Orchestrator → Audit     : Log round results

Phase E: Evaluation
  21. QA Agent → Model        : Evaluate on validation set
  22. QA Agent → Audit        : Log accuracy, loss, drift
  23. QA Agent → Orchestrator  : Round report
```

## Gate Fail-Fast Behavior

If any gate fails for a node's update:
- Remaining gates are **skipped** (fail-fast)
- Update is **rejected** from aggregation
- Node's trust score is **decreased**
- Rejection is logged in audit trail

## Trust Score Updates Per Round

| Validation Result | Trust Change |
|-------------------|-------------|
| All 6 gates pass | +V(t)=1.0 → trust increases |
| Any gate fails | +V(t)=0.0 → trust decreases |
| Trust < 0.5 | Node quarantined (excluded from future rounds) |
| Trust ≥ 0.8 | Full participation (update weight = trust score) |
| 0.5 ≤ Trust < 0.8 | Restricted (reduced weight, tighter thresholds) |

## Timing Constraints

- Node certificate must not be expired before round starts
- Update nonce must be from current round (anti-replay)
- All node submissions must arrive within round timeout
- Late submissions are rejected (logged as freshness failure)
