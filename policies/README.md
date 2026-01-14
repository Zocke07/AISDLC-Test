# Security Policies

## Overview

In the ZT-AISDLC framework, **Policies** are the authoritative source for all access control and security decisions. Policies define what subjects can do, under what conditions, and with what constraints.

## Policy Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         POLICY ARCHITECTURE                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                      POLICY DECISION POINT (PDP)                     │   │
│  │                                                                       │   │
│  │   ┌─────────────────┐    ┌─────────────────┐    ┌────────────────┐   │   │
│  │   │ Policy          │    │ Policy          │    │ Decision       │   │   │
│  │   │ Retrieval       │───▶│ Evaluation      │───▶│ Output         │   │   │
│  │   └─────────────────┘    └─────────────────┘    └────────────────┘   │   │
│  │            │                     │                      │             │   │
│  │            │                     │                      │             │   │
│  └────────────┼─────────────────────┼──────────────────────┼─────────────┘   │
│               │                     │                      │                 │
│               ▼                     ▼                      ▼                 │
│  ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────────────┐    │
│  │  POLICY STORE   │   │  CONTEXT        │   │  AUDIT LOG              │    │
│  │                 │   │  PROVIDERS      │   │                         │    │
│  │  - Access Ctrl  │   │  - Subject Info │   │  - Decision Record      │    │
│  │  - Data Protect │   │  - Resource Info│   │  - Policy Applied       │    │
│  │  - Audit        │   │  - Trust Scores │   │  - Timestamp            │    │
│  └─────────────────┘   └─────────────────┘   └─────────────────────────┘    │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Policy Categories

### Access Control Policies
Define who can access what resources under what conditions.
- [Access Control Policy Schema](access-control-policies/README.md)

### Data Protection Policies
Define how data must be protected throughout its lifecycle.
- [Data Protection Policy Schema](data-protection-policies/README.md)

### Audit Policies
Define what must be logged and how audit trails are maintained.
- [Audit Policy Schema](audit-policies/README.md)

## Policy Structure

```yaml
policy_structure:
  
  metadata:
    policy_id: "POLICY-XXX-001"
    version: "1.0.0"
    created_by: "policy_authority_subject_id"
    effective_date: "2026-01-14"
    expiration_date: "2027-01-14"
  
  scope:
    subjects: ["subject_types or specific IDs"]
    resources: ["resource_types or specific IDs"]
    actions: ["action_types"]
  
  rules:
    - rule_id: "RULE-001"
      effect: "permit | deny"
      conditions:
        - attribute: "subject.trust_score"
          operator: ">="
          value: 0.5
      obligations:
        - action: "log_access"
  
  default_decision: "deny"  # Zero Trust default
  
  audit:
    log_evaluations: true
    log_decisions: true
```

## Policy Evaluation

### Evaluation Order
1. Collect all applicable policies
2. Evaluate each policy against request context
3. Apply combining algorithm
4. Apply obligations
5. Return decision with audit trail

### Combining Algorithms

| Algorithm | Description | Zero Trust Suitability |
|-----------|-------------|----------------------|
| Deny Override | Any deny results in deny | **Recommended** |
| Permit Override | Any permit results in permit | Not recommended |
| First Applicable | First matching rule applies | Acceptable |
| Only One Applicable | Exactly one policy must match | Specialized |

## Policy Lifecycle

```yaml
policy_lifecycle:
  
  creation:
    - author: "policy_authority"
    - review: "second_policy_authority"
    - approval: "dual_control"
    - signing: "cryptographic"
    - publishing: "to_policy_store"
  
  modification:
    - change_request: "documented"
    - impact_assessment: "required"
    - review: "dual_control"
    - versioning: "semantic"
    - deployment: "controlled"
  
  retirement:
    - deprecation_notice: "advance"
    - replacement_policy: "required"
    - archival: "with_audit_trail"
```

## Default Policies

### Default Deny Policy
```yaml
default_deny:
  policy_id: "POLICY-DEFAULT-DENY"
  description: "Zero Trust default - deny all unless explicitly permitted"
  effect: "deny"
  applies_to: "all_requests_without_matching_permit_policy"
```

### Default Audit Policy
```yaml
default_audit:
  policy_id: "POLICY-DEFAULT-AUDIT"
  description: "Log all access decisions"
  obligations:
    - log_all_access_attempts
    - log_all_decisions
    - retain_for_7_years
```

---

*Policies are the source of truth for Zero Trust decisions.*
