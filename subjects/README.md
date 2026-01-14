# Zero Trust Subjects

## Overview

In the ZT-AISDLC framework, **Subjects** are the primary actors in the development lifecycle. Unlike traditional "agents" that are implicitly trusted system components, Zero Trust Subjects are:

1. **Untrusted by Default** - No subject is granted inherent trust
2. **Identity-Bound** - Every subject has a verifiable identity
3. **Capability-Constrained** - Subjects can only perform explicitly authorized actions
4. **Continuously Verified** - Trust is evaluated at every interaction

## Subject vs. Agent Distinction

| Aspect | Traditional Agent | Zero Trust Subject |
|--------|-------------------|-------------------|
| Trust Model | Implicitly trusted | Explicitly untrusted |
| Identity | Role-based persona | Cryptographic identity |
| Capabilities | Unlimited within role | Explicitly enumerated |
| Verification | One-time at start | Continuous |
| Access Control | Role-based (RBAC) | Attribute-based (ABAC) |
| Audit | Optional | Mandatory |

## Subject Identity Model

Every subject in ZT-AISDLC must possess:

```yaml
subject_identity:
  # Unique cryptographic identifier
  subject_id: "zt-subject-[uuid]"
  
  # Subject classification
  subject_type: "analyst | architect | developer | verifier | policy_authority"
  
  # Capability claims (what the subject can do)
  capabilities:
    - capability_id: "CAP-XXX"
      resource_type: "artifact | boundary | api"
      actions: ["read", "write", "verify"]
      constraints: {}
  
  # Trust attributes (evaluated dynamically)
  trust_attributes:
    initial_trust_score: 0.0  # Subjects start with zero trust
    trust_decay_rate: "continuous"
    reverification_interval: "per_action"
  
  # Audit binding
  audit_binding:
    all_actions_logged: true
    non_repudiation: true
```

## Subject Lifecycle

```mermaid
flowchart TB
    R["1️⃣ REGISTRATION<br/>Subject identity created with zero trust"]
    C["2️⃣ CAPABILITY ASSIGNMENT<br/>Policy Authority grants specific capabilities"]
    A["3️⃣ ACTIVATION<br/>Subject activated with identity token"]
    O["4️⃣ OPERATION<br/>• Every action requires policy evaluation<br/>• Trust score updated based on behavior<br/>• All actions logged for audit"]
    S["5️⃣ SUSPENSION<br/>Subject can be suspended if trust violated"]
    D["6️⃣ DEACTIVATION<br/>Subject identity revoked, audit trail preserved"]
    
    R --> C --> A --> O
    O --> S
    S --> D
    O --> D
```

## Subject Definitions

| Subject | Security Role | Primary Capabilities |
|---------|---------------|---------------------|
| [Analyst Subject](analyst-subject.yaml) | Requirements security analysis | PRD/FRD access, threat identification |
| [Architect Subject](architect-subject.yaml) | Security architecture design | SRD access, trust boundary definition |
| [Developer Subject](developer-subject.yaml) | Secure implementation | Code access, implementation verification |
| [Verifier Subject](verifier-subject.yaml) | Security verification | All artifact read, verification attestation |
| [Policy Authority Subject](policy-authority-subject.yaml) | Policy governance | Policy definition, capability assignment |

## Least Privilege Principle

Each subject operates under strict least privilege:

```yaml
least_privilege_enforcement:
  principle: "Subjects can only access what they explicitly need"
  
  enforcement_rules:
    - rule: "No default capabilities"
      description: "Subjects have no capabilities until explicitly granted"
      
    - rule: "Time-bounded access"
      description: "Capabilities expire and require renewal"
      
    - rule: "Scope-limited access"
      description: "Capabilities are limited to specific artifacts/boundaries"
      
    - rule: "Action-specific access"
      description: "Read access does not imply write access"
```

## Trust Scoring Model

Subjects are assigned dynamic trust scores based on:

```yaml
trust_score_factors:
  positive_factors:
    - factor: "Successful verification"
      weight: +0.1
    - factor: "Consistent behavior pattern"
      weight: +0.05
    - factor: "Policy-compliant actions"
      weight: +0.05
      
  negative_factors:
    - factor: "Policy violation attempt"
      weight: -0.5
    - factor: "Anomalous behavior"
      weight: -0.3
    - factor: "Failed verification"
      weight: -0.2
      
  trust_thresholds:
    high_trust: ">= 0.8"
    medium_trust: "0.5 - 0.79"
    low_trust: "0.2 - 0.49"
    untrusted: "< 0.2"
```

## Subject Interaction Model

All subject-to-subject interactions must:

1. **Go through the Policy Enforcement Point** - No direct communication
2. **Present identity claims** - Both subjects verify each other
3. **Be logged** - Full audit trail of interaction
4. **Be policy-evaluated** - Access decision made for each interaction

```mermaid
flowchart TB
    A["👤 Subject A"]
    PEP["🔒 Policy Enforcement Point"]
    PDP["📋 Policy Decision Point"]
    Decision["⚖️ Access Decision"]
    B["👤 Subject B"]
    Log["📝 Audit Log"]
    
    A --> PEP --> PDP --> Decision --> B
    PEP --> Log
    Decision --> Log
```

---

*Subjects in ZT-AISDLC are security principals, not productivity personas.*
