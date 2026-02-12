# Workflow: Security Audit

## Overview

Continuous security monitoring workflow. The Security Auditor Agent
performs both per-round scans and periodic deep audits of the entire
system state.

## Primary Agent

**Security Auditor Agent** (`security-auditor-agent`)

## Trigger Types

| Trigger | Frequency | Scope |
|---------|-----------|-------|
| Per-round scan | Every round | Current round events |
| Periodic deep audit | Every 10 rounds | Full system state |
| Alert-triggered | On anomaly detection | Targeted investigation |

## Per-Round Scan Sequence

```
Step 1: Auditor → Gate Logs    : Review all gate pass/fail results
Step 2: Auditor → Trust Scores : Check for sudden trust drops
Step 3: Auditor → Audit Trail  : Verify no unauthorized actions logged
Step 4: Auditor → Metrics      : Check for accuracy degradation
Step 5: Auditor → Report       : Generate round security summary
```

## Per-Round Checks

| Check | What | Alert Condition |
|-------|------|-----------------|
| Gate anomalies | Gate fail rate > 30% | Possible coordinated attack |
| Trust decay | Any node trust dropped > 0.15 in one round | Compromised node |
| Unauthorized access | Any DENY decisions in agent auth | Rogue agent attempt |
| Model drift | Accuracy drop > 5% from previous round | Possible poisoning |
| Latency spike | Round latency > 2x average | DoS or resource exhaustion |

## Periodic Deep Audit Sequence

```
Step 1: Auditor → Provenance   : Validate ALL artifact chains
Step 2: Auditor → CA           : Check for expired/revoked certificates
Step 3: Auditor → Trust History : Analyze trust score trajectories
Step 4: Auditor → Policy Engine : Verify policy consistency
Step 5: Auditor → Cross-Check  : Correlate Sybil patterns
Step 6: Auditor → Report       : Generate deep audit report
```

## Sybil Detection (Deep Audit)

Cross-correlate trust scores and update patterns:
- Pearson correlation between node update magnitudes
- If correlation > 0.9 between two nodes → flag as potential Sybil
- Report to Node Registrar for investigation

## Audit Report Schema

```yaml
audit_report:
  round: <int>
  type: "per-round" | "deep" | "triggered"
  timestamp: <ISO 8601>
  findings:
    - severity: "critical" | "warning" | "info"
      category: "poisoning" | "auth" | "trust" | "integrity"
      description: <string>
      affected_nodes: [<node_id>]
      recommended_action: <string>
  overall_status: "secure" | "degraded" | "compromised"
```

## Read-Only Constraint

The Security Auditor Agent has **read-only** access to all system components.
It can observe and report but cannot:
- Modify trust scores
- Revoke certificates
- Reject updates
- Deploy models

This prevents a compromised auditor from disrupting operations.
