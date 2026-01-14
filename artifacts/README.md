# Security-Critical Artifacts

## Overview

In the ZT-AISDLC framework, **Artifacts** are not merely documentation outputs—they are **Security-Critical Trust Anchors** that form the foundation of the traceability chain. Every artifact is:

1. **Integrity-Protected** - Cryptographic hash ensures tampering is detected
2. **Access-Controlled** - Policy governs who can read/modify
3. **Traceability-Linked** - Connected to parent and child artifacts
4. **Version-Controlled** - Full history with immutable audit trail
5. **Signed** - Non-repudiable attribution to creating subject

## Document vs. Security Artifact Distinction

| Aspect | Traditional Document | Security Artifact |
|--------|---------------------|-------------------|
| Purpose | Information storage | Trust anchor |
| Integrity | Optional | Mandatory (hashed) |
| Access | Open/role-based | Policy-enforced |
| Modification | Free | Controlled with audit |
| Attribution | Author name | Cryptographic signature |
| Versioning | Optional | Mandatory with chain |
| Traceability | Cross-references | Enforced links |

## Artifact Security Model

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         ARTIFACT SECURITY MODEL                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                        ARTIFACT ENVELOPE                            │   │
│  │  ┌────────────────────────────────────────────────────────────────┐ │   │
│  │  │  METADATA                                                      │ │   │
│  │  │  - artifact_id: "ART-PRD-001-v1.0"                            │ │   │
│  │  │  - artifact_type: "PRD"                                       │ │   │
│  │  │  - classification: "confidential"                             │ │   │
│  │  │  - created_by: "zt-subject-analyst-00000001"                  │ │   │
│  │  │  - created_at: "2026-01-14T10:00:00Z"                         │ │   │
│  │  │  - integrity_hash: "sha256:abc123..."                         │ │   │
│  │  └────────────────────────────────────────────────────────────────┘ │   │
│  │  ┌────────────────────────────────────────────────────────────────┐ │   │
│  │  │  TRACEABILITY                                                  │ │   │
│  │  │  - parent_artifacts: []                                       │ │   │
│  │  │  - child_artifacts: ["ART-FRD-001"]                           │ │   │
│  │  │  - traceability_chain_hash: "sha256:xyz789..."                │ │   │
│  │  └────────────────────────────────────────────────────────────────┘ │   │
│  │  ┌────────────────────────────────────────────────────────────────┐ │   │
│  │  │  ACCESS POLICY                                                 │ │   │
│  │  │  - read: ["analyst", "architect", "verifier"]                 │ │   │
│  │  │  - write: ["analyst"]                                         │ │   │
│  │  │  - verify: ["verifier"]                                       │ │   │
│  │  │  - policy_id: "POLICY-ART-PRD-001"                            │ │   │
│  │  └────────────────────────────────────────────────────────────────┘ │   │
│  │  ┌────────────────────────────────────────────────────────────────┐ │   │
│  │  │  SIGNATURES                                                    │ │   │
│  │  │  - creator_signature: "Ed25519:..."                           │ │   │
│  │  │  - verifier_signatures: ["Ed25519:..."]                       │ │   │
│  │  │  - approval_signatures: ["Ed25519:..."]                       │ │   │
│  │  └────────────────────────────────────────────────────────────────┘ │   │
│  │  ┌────────────────────────────────────────────────────────────────┐ │   │
│  │  │  CONTENT                                                       │ │   │
│  │  │  [Actual artifact content - requirements, specifications...]  │ │   │
│  │  └────────────────────────────────────────────────────────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Artifact Types

| Artifact Type | Phase | Security Role | Trust Level |
|--------------|-------|---------------|-------------|
| PRD | Requirements | Root trust anchor | High |
| FRD | Requirements | Security requirements source | High |
| THREAT_MODEL | Design | Threat documentation | Critical |
| SRD | Design | Security architecture | Critical |
| API_SPEC | Design | API security contract | Critical |
| CODE | Implementation | Executable artifact | Critical |
| TEST | Implementation | Verification evidence | High |
| ATTESTATION | Verification | Trust attestation | Critical |
| DEPLOYMENT | Deployment | Production artifact | Critical |

## Artifact Lifecycle

```yaml
artifact_lifecycle:
  
  creation:
    - subject_identity_verified
    - capability_checked
    - content_created
    - integrity_hash_computed
    - creator_signature_applied
    - traceability_link_established
    - audit_logged
  
  modification:
    - subject_identity_verified
    - write_capability_checked
    - modification_applied
    - new_hash_computed
    - new_signature_applied
    - version_incremented
    - previous_version_preserved
    - child_artifacts_notified
    - audit_logged
  
  access:
    - subject_identity_verified
    - read_capability_checked
    - access_policy_evaluated
    - content_delivered
    - audit_logged
  
  verification:
    - verifier_identity_verified
    - independence_checked
    - integrity_verified
    - traceability_verified
    - verifier_signature_applied
    - audit_logged
  
  archival:
    - retention_policy_checked
    - archive_copy_created
    - archive_integrity_preserved
    - audit_trail_completed
    - original_preserved_or_deleted
```

## Traceability Chain

The traceability chain is a cryptographic link between artifacts:

```
PRD-001 (Hash: A)
    │
    ├── traceable_to
    │
    ▼
FRD-001 (Hash: B, Parent: A)
    │
    ├── traceable_to
    │
    ▼
SRD-001 (Hash: C, Parent: B)
    │
    ├── traceable_to
    │
    ▼
IMPL-001 (Hash: D, Parent: C)
    │
    ├── traceable_to
    │
    ▼
ATT-001 (Hash: E, Verifies: D, C, B, A)
```

### Chain Verification

```yaml
chain_verification:
  method: "recursive_hash_verification"
  
  verification_steps:
    - step: "Verify artifact integrity"
      action: "Compare computed hash with stored hash"
      
    - step: "Verify parent link"
      action: "Verify parent hash matches parent artifact"
      
    - step: "Verify signatures"
      action: "Verify all signatures are valid"
      
    - step: "Verify chain continuity"
      action: "Recursively verify to root artifact"
  
  failure_handling:
    integrity_failure: "quarantine_artifact"
    chain_break: "flag_for_investigation"
    signature_failure: "reject_artifact"
```

## Artifact Templates

| Template | Purpose | Security Requirements |
|----------|---------|----------------------|
| [PRD Template](prd/PRD_Template.md) | Product requirements | Stakeholder approval, threat context |
| [FRD Template](frd/FRD_Template.md) | Functional requirements | Security requirements section |
| [SRD Template](srd/SRD_Template.md) | System requirements | Threat model, security controls |
| [API Specification](srd/API_Security_Specification_Template.md) | API contracts | Security specification section |
| [Verification Report](verification/Verification_Report_Template.md) | Verification evidence | Independent verification |

## Access Control

All artifact access is governed by policy:

```yaml
access_control:
  
  model: "ABAC"  # Attribute-Based Access Control
  
  attributes:
    subject_attributes:
      - subject_type
      - trust_score
      - capabilities
      
    artifact_attributes:
      - artifact_type
      - classification
      - phase
      - status
      
    context_attributes:
      - action_requested
      - request_time
      - request_source
  
  decision_process:
    1. "Collect all relevant attributes"
    2. "Evaluate against policy rules"
    3. "Compute access decision"
    4. "Log decision with context"
    5. "Enforce decision"
```

## Integrity Verification

```yaml
integrity_verification:
  
  hash_algorithm: "SHA-256"
  signature_algorithm: "Ed25519"
  
  verification_triggers:
    - "On every read access"
    - "Before any modification"
    - "During boundary crossing"
    - "Periodic integrity audit"
  
  verification_scope:
    - content_hash: "Verify content integrity"
    - metadata_hash: "Verify metadata integrity"
    - signature_chain: "Verify all signatures"
    - traceability_chain: "Verify parent links"
```

---

*Artifacts are trust anchors, not just documents.*
