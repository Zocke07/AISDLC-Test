# Workflow: Model Deployment

## Overview

Governs the promotion of a validated global model to production deployment.
Requires multi-agent approval and complete provenance chain verification.

## Primary Agent

**Aggregation Orchestrator** (`aggregation-orchestrator`)

## Trigger

Model meets deployment criteria after K consecutive rounds of stable
accuracy above threshold.

## Prerequisites

- Model has completed at least 10 rounds of training
- Accuracy on validation set exceeds deployment threshold
- No unresolved security audit findings
- Complete provenance chain from genesis to current state

## Sequence

```
Step 1:  QA Agent → Orchestrator  : Declare model ready (accuracy, loss metrics)
Step 2:  Orchestrator → PEP-5     : Evaluate deployment policy
Step 3:  PEP-5 → Policy           : Check deployment_readiness rules
Step 4:  Orchestrator → Validator  : Verify model artifact integrity
Step 5:  Validator → Chain         : Validate provenance chain (all links)
Step 6:  Validator → Signer       : Verify artifact signature
Step 7:  Validator → Orchestrator  : Integrity confirmed
Step 8:  Security Auditor → Audit  : Review audit trail for anomalies
Step 9:  Security Auditor → Orch.  : Security clearance (no blockers)
Step 10: Orchestrator → Store      : Tag model as "production"
Step 11: Orchestrator → Provenance : Record deployment event
Step 12: Orchestrator → Audit      : Log deployment decision
```

## Deployment Criteria

| Criterion | Threshold | Measured By |
|-----------|-----------|-------------|
| Accuracy | ≥ configurable | QA Agent |
| Accuracy stability | ±2% over last 5 rounds | QA Agent |
| Provenance chain | Complete, unbroken | Chain Validator |
| Trust scores | All participating nodes ≥ 0.5 | Trust Engine |
| Security audit | No critical findings | Security Auditor |

## Rollback Procedure

If a deployed model causes degradation:
1. Security Auditor detects anomaly
2. Orchestrator reverts to previous model version
3. All nodes receive reverted model
4. Incident is logged in audit trail
5. Investigation workflow is triggered
