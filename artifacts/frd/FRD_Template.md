# FRD - [Module Name]

<!-- 
ZT-AISDLC Security-Critical Artifact
This document is a Trust Anchor in the traceability chain.
All modifications are logged and require signature.
-->

---

## Artifact Security Envelope

```yaml
artifact_metadata:
  artifact_id: "ART-FRD-[XXX]"
  artifact_type: "FRD"
  version: "1.0.0"
  status: "draft"  # draft | in_review | approved | verified
  classification: "confidential"
  phase: "requirements"

security_envelope:
  integrity:
    hash_algorithm: "SHA-256"
    content_hash: "[TO BE COMPUTED]"
  signatures: []
  
traceability:
  chain_position: "intermediate"
  parent_artifacts:
    - artifact_id: "ART-PRD-[XXX]"
      relationship: "derives_from"
  child_artifacts: []

access_policy:
  policy_id: "POLICY-ART-FRD-[XXX]"
  read: ["analyst", "architect", "developer", "verifier"]
  write: ["analyst"]
  verify: ["verifier"]
```

---

## 1. Module Overview

### 1.1 Module Purpose
<!-- Describe what problem this module solves -->

### 1.2 Security Context
<!-- Security classification and handling requirements -->

| Attribute | Value |
|-----------|-------|
| Data Classification | [Public/Internal/Confidential/Secret] |
| Contains PII | [Yes/No] |
| Contains Credentials | [No - MUST be No] |
| Regulatory Scope | [GDPR/HIPAA/PCI-DSS/None] |

### 1.3 Module Dependencies
<!-- Related modules and trust relationships -->

| Dependency | Trust Relationship | Security Implication |
|------------|-------------------|---------------------|
| [Module] | [Trusted/Verified/Untrusted] | [Implication] |

---

## 2. Functional Requirements

### 2.1 User Stories

#### US-[XXX]-001: [User Story Title]

**Story Description:**
- **As a** [User role]
- **I want to** [Action to perform]
- **So that** [Value achieved]

**Security Classification:** [Standard/Elevated/Critical]

**Acceptance Criteria:**

| AC ID | Criterion | Security Relevance |
|-------|-----------|-------------------|
| AC-[XXX]-001-1 | [Criterion description] | [None/Auth/Authz/Data Protection] |
| AC-[XXX]-001-2 | [Criterion description] | [None/Auth/Authz/Data Protection] |

**Traceability:**
- PRD Reference: PRD-[XXX], Section [X]
- Security Requirement: SEC-[XXX] (if applicable)

---

## 3. Security Requirements

<!-- MANDATORY SECTION - This section MUST be completed -->

### 3.1 Authentication Requirements

| Requirement ID | Description | Priority |
|---------------|-------------|----------|
| AUTH-[XXX]-001 | [Requirement] | [Must/Should/May] |

### 3.2 Authorization Requirements

| Requirement ID | Description | Priority |
|---------------|-------------|----------|
| AUTHZ-[XXX]-001 | [Requirement] | [Must/Should/May] |

### 3.3 Data Protection Requirements

| Requirement ID | Description | Data Type | Protection Level |
|---------------|-------------|-----------|------------------|
| DATA-[XXX]-001 | [Requirement] | [Type] | [Encryption/Masking/etc.] |

### 3.4 Audit Requirements

| Requirement ID | Description | Retention |
|---------------|-------------|-----------|
| AUDIT-[XXX]-001 | [What must be logged] | [Duration] |

---

## 4. Threat Identification

<!-- MANDATORY SECTION - Security threats identified from requirements -->

### 4.1 Asset Inventory

| Asset ID | Asset Description | Classification | Protection Required |
|----------|------------------|----------------|---------------------|
| ASSET-[XXX]-001 | [Description] | [Classification] | [Yes/No] |

### 4.2 Initial Threat Surface

| Threat ID | Threat Description | STRIDE Category | Affected Assets |
|-----------|-------------------|-----------------|-----------------|
| THREAT-[XXX]-001 | [Description] | [S/T/R/I/D/E] | [Asset IDs] |

### 4.3 Security Assumptions

| Assumption ID | Assumption | Validated |
|--------------|------------|-----------|
| ASSUME-[XXX]-001 | [Assumption made] | [Yes/No/Pending] |

---

## 5. Traceability Matrix

| PRD Requirement | FRD User Story | Security Requirement | Verification Method |
|-----------------|----------------|---------------------|---------------------|
| PRD-[XXX] | US-[XXX]-001 | SEC-[XXX] | [Method] |

---

## 6. Non-Functional Requirements

### 6.1 Performance Requirements
<!-- With security implications noted -->

### 6.2 Availability Requirements
<!-- With security implications noted -->

---

## 7. Glossary

| Term | Definition | Security Relevance |
|------|------------|-------------------|
| [Term] | [Definition] | [Relevance] |

---

## 8. Revision History

| Date | Version | Author Subject ID | Change Description | Signature |
|------|---------|-------------------|-------------------|-----------|
| [Date] | 1.0.0 | zt-subject-analyst-[XXX] | Initial version | [Pending] |

---

## 9. Approval Record

| Role | Subject ID | Decision | Date | Signature |
|------|-----------|----------|------|-----------|
| Analyst | zt-subject-analyst-[XXX] | Created | [Date] | [Signature] |
| Verifier | zt-subject-verifier-[XXX] | [Pending] | [Date] | [Pending] |

---

<!-- 
VERIFICATION CHECKLIST (For Verifier Use)
- [ ] All user stories traced to PRD
- [ ] Security requirements section complete
- [ ] Threat identification complete
- [ ] Asset inventory complete
- [ ] No speculative content
- [ ] All sources cited
- [ ] Traceability matrix complete
-->
