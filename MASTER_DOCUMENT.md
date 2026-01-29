# ZT-AISDLC Framework - Comprehensive Master Reference Document

**Framework**: Zero Trust-Oriented AI Software Development Life Cycle (ZT-AISDLC)  
**Version**: 2.0.0-research  
**Classification**: Academic Research Prototype - Master's Thesis  
**Date**: January 2026  
**Document Purpose**: Complete framework reference for NotebookLM context analysis

---

## EXECUTIVE SUMMARY

### What is ZT-AISDLC?

ZT-AISDLC is a **security-first framework** that applies Zero Trust principles ("Never Trust, Always Verify") to AI-assisted software development in federated and edge AI environments. Unlike traditional productivity-focused AI coding tools, ZT-AISDLC is designed for **high-assurance environments** requiring formal security governance.

**Core Innovation**: This framework treats AI agents as **untrusted subjects** requiring continuous verification, models SDLC phases as **trust boundaries** with entry/exit policies, and enforces security through **API-level policy evaluation**.

### Master's Thesis Context

**Title**: Integrating Zero-Trust Principles into the AI Software Development Life Cycle for Federated Edge AI Systems

**Research Approach**: Virtual laboratory using real open-source AI models (Llama 3 8B, CodeLlama 7B, DeepSeek Coder 6.7B, StarCoder 1B, TinyLlama 1.1B) running on an Nvidia RTX 4000 Ada GPU in a containerized federated edge simulation.

**Timeline**: 18-week research plan with 6 experimental validations  
**Environment**: 6-node virtual federated architecture (1 cloud + 5 edge nodes)  
**Methodology**: Comparative evaluation against Microsoft SDL and NIST SSDF baselines

### Framework Differentiation

**NOT a productivity tool** - This is a **security governance framework** designed for:
- Federated AI systems with distributed trust requirements
- Edge AI deployments with limited connectivity to central authorities
- High-assurance environments requiring formal security governance
- Multi-agent AI orchestration with explicit trust boundaries

---

## PART 1: FOUNDATIONAL PRINCIPLES

### 1.1 Zero Trust Core Axiom

> **"Never Trust, Always Verify"**

Every action in the framework requires:
1. **Identity Verification** - Who is making the request?
2. **Policy Evaluation** - Is this action authorized?
3. **Integrity Protection** - Is the output tamper-proof?
4. **Audit Logging** - Is this action recorded?

### 1.2 Five Zero Trust Principles Applied

| Principle | Framework Implementation |
|-----------|-------------------------|
| **Never Trust, Always Verify** | All subject actions require policy evaluation at every API call |
| **Assume Breach** | Cryptographic traceability enables forensic analysis of any compromise |
| **Least Privilege** | Subjects receive only explicitly granted, time-bounded capabilities |
| **Verify Explicitly** | Independent verification boundary with attestation requirements |
| **Secure All Pathways** | API enforcement points at every trust boundary transition |

### 1.3 Conceptual Architecture

**Four Core Components**:

1. **SUBJECTS** - AI agents reconceptualized as untrusted principals requiring continuous verification
2. **TRUST BOUNDARIES** - SDLC phases reconceptualized as security perimeters with entry/exit policies
3. **ARTIFACTS** - Development documents reconceptualized as security-critical trust anchors with integrity protection
4. **API ENFORCEMENT LAYER** - APIs as the primary surface where Zero Trust policies are operationalized

**Architectural Flow**:
```
Subject (Identity Claims) 
  → Policy Decision Point (Identity Verification, Trust Scoring, Policy Evaluation)
  → Policy Enforcement Point (API Gateway, Workflow Controller, Artifact Access)
  → Trust Boundaries (Requirements → Design → Implementation → Verification → Deployment)
  → Artifacts (PRD → FRD → SRD → Code → Tests)
  → Cryptographic Audit Chain (Hash-Linked Traceability, Non-Repudiation)
```

---

## PART 2: CORE COMPONENTS DETAILED

### 2.1 SUBJECTS (Not Agents)

**Definition**: In ZT-AISDLC, AI agents are reconceptualized as **Subjects**—entities that are untrusted by default and require continuous verification.

#### Subject vs. Agent Distinction

| Aspect | Traditional Agent | Zero Trust Subject |
|--------|-------------------|-------------------|
| Trust Model | Implicitly trusted | Explicitly untrusted |
| Identity | Role-based persona | Cryptographic identity (Ed25519) |
| Capabilities | Unlimited within role | Explicitly enumerated |
| Verification | One-time at start | Continuous per-action |
| Access Control | Role-based (RBAC) | Attribute-based (ABAC) |
| Audit | Optional | Mandatory, non-repudiable |

#### Subject Identity Model

Every subject must possess:
- **subject_id**: Unique cryptographic identifier (e.g., "zt-subject-analyst-001")
- **subject_type**: Classification (analyst, architect, developer, verifier, policy_authority)
- **capabilities**: Explicit permissions with resource types and actions
- **trust_attributes**: Dynamic trust score (starts at 0.0, updated based on behavior)
- **security_constraints**: What the subject must never do
- **audit_binding**: All actions logged with non-repudiation

#### Subject Types Defined

1. **Analyst Subject** (analyst-subject.yaml)
   - **Security Role**: Requirements security analysis
   - **Primary Capabilities**: PRD/FRD read/write access, threat identification, security requirements extraction
   - **Key Constraints**: Cannot modify design artifacts, cannot approve deployment

2. **Architect Subject** (architect-subject.yaml)
   - **Security Role**: Security architecture design
   - **Primary Capabilities**: SRD read/write access, trust boundary definition, threat modeling
   - **Key Constraints**: Cannot modify implementation code, requires FRD approval before starting

3. **Developer Subject** (developer-subject.yaml)
   - **Security Role**: Secure implementation
   - **Primary Capabilities**: Code read/write access, implementation against SRD, unit testing
   - **Key Constraints**: Cannot bypass verification, cannot access production secrets

4. **Verifier Subject** (verifier-subject.yaml)
   - **Security Role**: Independent security verification
   - **Primary Capabilities**: All artifact read access, verification attestation, security testing
   - **Key Constraints**: Cannot modify artifacts, cannot approve own work

5. **Policy Authority Subject** (policy-authority-subject.yaml)
   - **Security Role**: Policy governance and capability assignment
   - **Primary Capabilities**: Policy definition, capability assignment, subject provisioning
   - **Key Constraints**: Actions fully audited, cannot bypass own policies

#### Subject Lifecycle

1. **REGISTRATION** - Subject identity created with zero initial trust
2. **CAPABILITY ASSIGNMENT** - Policy Authority grants specific capabilities
3. **ACTIVATION** - Subject activated with identity token
4. **OPERATION** - Every action requires policy evaluation, trust score updated, all actions logged
5. **SUSPENSION** - Subject can be suspended if trust violated
6. **DEACTIVATION** - Subject identity revoked, audit trail preserved

#### Least Privilege Enforcement

- **No default capabilities** - Subjects have no permissions until explicitly granted
- **Time-bounded access** - Capabilities expire and require renewal
- **Scope-limited access** - Capabilities limited to specific artifacts/boundaries
- **Action-specific access** - Read access does not imply write access

---

### 2.2 TRUST BOUNDARIES (Not Workflows)

**Definition**: In ZT-AISDLC, SDLC phases are reconceptualized as **Trust Boundaries**—security perimeters requiring policy evaluation for every transition.

#### Workflow vs. Trust Boundary Distinction

| Aspect | Traditional Workflow | Zero Trust Boundary |
|--------|---------------------|---------------------|
| Purpose | Task automation | Security enforcement |
| Transition | Automatic | Policy-evaluated |
| Identity | Assumed | Cryptographically verified |
| Authorization | Implicit | Explicit |
| Audit | Optional | Mandatory |
| Failure Mode | Retry/skip | Deny/quarantine |

#### Trust Boundary Model

Each boundary has:
- **entry_policy**: Prerequisites to enter (attestations, approvals, artifact dependencies)
- **exit_policy**: Requirements to leave (verifications, completeness checks, signatures)
- **internal_activities**: What happens within the boundary
- **enforcement_points**: Where policy is checked (API endpoints)

#### Five Trust Boundaries Defined

1. **Requirements Boundary** (requirements-boundary.yaml)
   - **Phase**: Requirements elicitation and validation
   - **Security Focus**: Asset identification, initial threat elicitation
   - **Entry Policy**: Project authorization, Policy Authority approval
   - **Exit Policy**: Security-annotated PRD approved, initial threat model documented
   - **Artifacts Produced**: PRD, FRD, initial threat model
   - **Subjects Allowed**: Analyst, Policy Authority

2. **Design Boundary** (design-boundary.yaml)
   - **Phase**: System and security architecture design
   - **Security Focus**: Architecture security review, trust boundary definition, comprehensive threat modeling
   - **Entry Policy**: Approved FRD from Requirements Boundary
   - **Exit Policy**: Security-enforced SRD approved, threat model complete, API security specs defined
   - **Artifacts Produced**: SRD, API specifications, detailed threat model
   - **Subjects Allowed**: Architect, Analyst (read-only)

3. **Implementation Boundary** (implementation-boundary.yaml)
   - **Phase**: Secure coding and development
   - **Security Focus**: Secure coding practices, vulnerability prevention
   - **Entry Policy**: Approved SRD from Design Boundary
   - **Exit Policy**: Code passes security scans, unit tests pass, traceability to SRD verified
   - **Artifacts Produced**: Source code, unit tests, security test results
   - **Subjects Allowed**: Developer, Architect (read-only)

4. **Verification Boundary** (verification-boundary.yaml)
   - **Phase**: Independent security verification and testing
   - **Security Focus**: Security testing, vulnerability assessment, attestation
   - **Entry Policy**: Code from Implementation Boundary, security test plan
   - **Exit Policy**: Verification report complete, all critical issues resolved, Verifier attestation signed
   - **Artifacts Produced**: Verification report, attestation, security test results
   - **Subjects Allowed**: Verifier (independent, cannot be the Developer)

5. **Deployment Boundary** (deployment-boundary.yaml)
   - **Phase**: Secure deployment and configuration
   - **Security Focus**: Deployment authorization, configuration validation, production readiness
   - **Entry Policy**: Verifier attestation, deployment approval from Policy Authority
   - **Exit Policy**: Deployment manifest signed, configuration audited, runtime monitoring enabled
   - **Artifacts Produced**: Deployment manifest, configuration files, deployment logs
   - **Subjects Allowed**: Policy Authority, Verifier (read-only)

#### Boundary Crossing Protocol

Every boundary crossing follows this mandatory protocol:

**Step 1: Identity Assertion**
- Subject presents identity token
- Subject declares intended action
- Subject declares target boundary

**Step 2: Policy Evaluation**
- PDP verifies identity token validity
- PDP verifies subject capabilities
- PDP evaluates boundary policy
- PDP calculates trust score impact

**Step 3: Artifact Verification**
- Verify artifact integrity (hash check)
- Verify artifact completeness
- Verify traceability chain

**Step 4: Access Decision**
- PERMIT: Subject granted access, action logged
- DENY: Access denied, audit logged, trust score decremented

**Step 5: Post-Action Verification**
- Verify outputs meet exit policy
- Update traceability chain
- Increment trust score if successful

---

### 2.3 ARTIFACTS (Not Documents)

**Definition**: In ZT-AISDLC, development artifacts are reconceptualized as **Security-Critical Trust Anchors** that form the foundation of the traceability chain.

#### Document vs. Security Artifact Distinction

| Aspect | Traditional Document | Security Artifact |
|--------|---------------------|-------------------|
| Purpose | Information storage | Trust anchor |
| Integrity | Optional | Mandatory (SHA-256 hashed) |
| Access | Open/role-based | Policy-enforced |
| Modification | Free | Controlled with audit |
| Attribution | Author name | Cryptographic signature (Ed25519) |
| Versioning | Optional | Mandatory with hash chain |
| Traceability | Cross-references | Enforced hash-linked chains |

#### Artifact Security Envelope

Every artifact is wrapped in a security envelope containing:

**Metadata**:
- artifact_id (e.g., "ART-PRD-001-v1.0")
- artifact_type (e.g., "PRD", "FRD", "SRD")
- classification (e.g., "confidential", "internal")
- created_by (subject_id of creator)
- created_at (ISO 8601 timestamp)
- integrity_hash (SHA-256 of content)

**Traceability**:
- parent_artifacts (array of parent artifact IDs)
- child_artifacts (array of child artifact IDs)
- chain_hash (SHA-256 of content + parent hashes)

**Access Policy**:
- read_subjects (who can read)
- write_subjects (who can modify)
- verify_subjects (who can attest)
- policy_id (reference to access control policy)

**Signatures**:
- creator_signature (Ed25519 signature)
- verifier_signatures (array of Ed25519 signatures)
- approval_signatures (array of Ed25519 signatures)

**Content**:
- Actual artifact content (Markdown, YAML, code, etc.)

#### Artifact Types and Trust Levels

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

#### Artifact Lifecycle

**Creation**:
1. Subject identity verified
2. Write capability checked
3. Content created
4. Integrity hash computed (SHA-256)
5. Creator signature applied (Ed25519)
6. Traceability link established to parent
7. Audit logged

**Modification**:
1. Subject identity verified
2. Write capability checked
3. Modification applied
4. New hash computed
5. New signature applied
6. Version incremented
7. Audit logged with diff

**Verification**:
1. Verifier subject identity verified
2. Artifact integrity checked (hash validation)
3. Traceability chain validated
4. Verification performed
5. Verifier signature applied
6. Attestation artifact created

**Deletion** (Rare):
1. Deletion authority verified
2. Dependent artifacts checked
3. Archive with complete audit trail
4. Tombstone record created

#### Traceability Chain Verification

Every artifact maintains a cryptographic chain:
```
PRD (Hash: abc123..., Signed by: Analyst)
  ↓ (traces to)
FRD (Hash: def456..., Signed by: Analyst, Parent Hash: abc123...)
  ↓ (traces to)
SRD (Hash: ghi789..., Signed by: Architect, Parent Hash: def456...)
  ↓ (traces to)
CODE (Hash: jkl012..., Signed by: Developer, Parent Hash: ghi789...)
  ↓ (traces to)
ATTESTATION (Hash: mno345..., Signed by: Verifier, Parent Hash: jkl012...)
```

**Verification Rules**:
- On read: Verify artifact integrity, check access policy, validate traceability chain
- On write: Verify modifier authority, compute new hash, update traceability chain, notify dependent artifacts
- On delete: Verify deletion authority, check dependent artifacts, archive with audit trail

---

### 2.4 API ENFORCEMENT LAYER (Primary Security Surface)

**Definition**: In ZT-AISDLC, APIs are the **primary enforcement surface** where Zero Trust principles are operationalized. All interactions flow through policy-aware APIs.

#### Why API-Level Enforcement?

1. **No Bypass Possible** - All access must go through enforcement points
2. **Consistent Policy Application** - Same policies applied everywhere
3. **Complete Audit Trail** - All API calls logged with full context
4. **Dynamic Policy Evaluation** - Real-time trust assessment at every call

#### API Request Flow (6 Steps)

**Step 1: SUBJECT IDENTITY ASSERTION**
- Subject provides identity token (JWT with Ed25519 signature)
- Subject provides capability claims
- Subject declares requested action and resource

**Step 2: POLICY DECISION POINT (PDP) EVALUATION**
- Verify identity token authenticity (signature validation)
- Evaluate capability claims against policies (OPA Rego)
- Calculate trust score for current context
- Retrieve relevant policies from policy store
- Issue access decision (PERMIT or DENY)

**Step 3: POLICY ENFORCEMENT POINT (PEP) ACTION**
- Enforce access decision
- Apply data transformation policies
- Apply rate limiting
- Log access attempt with full context
- Forward to resource if permitted

**Step 4: RESOURCE ACCESS**
- Resource accessed with enforced constraints
- Data protection policies applied
- Output sanitization performed

**Step 5: RESPONSE HANDLING**
- Apply response policies
- Audit log response
- Update trust score based on behavior
- Return to subject

**Step 6: CONTINUOUS MONITORING**
- Anomaly detection on access patterns
- Trust score decay over time
- Policy compliance monitoring

#### API Security Specification

Every API in ZT-AISDLC must implement:

**Transport Security**:
- Protocol: TLS 1.3 only
- Cipher Suites: TLS_AES_256_GCM_SHA384, TLS_CHACHA20_POLY1305_SHA256
- Certificate Validation: Strict
- Mutual TLS: Optional (required for elevated trust)

**Authentication**:
- Method 1: Bearer Token (JWT with Ed25519 signature)
  - Token validation: signature verification, expiration check, issuer validation, audience validation
- Method 2: Mutual TLS (for elevated trust level)

**Authorization**:
- Model: ABAC (Attribute-Based Access Control)
- Policy Language: Rego (OPA-compatible)
- Decision Caching: Disabled (real-time evaluation)
- Required Claims: subject_identity, subject_role, request_context, resource_classification

**Rate Limiting**:
- Enabled: True
- Algorithm: Token bucket per subject
- Limits: Subject-specific, policy-defined

**Audit Logging**:
- Level: Comprehensive
- Includes: request_timestamp, subject_identity, resource_accessed, decision_outcome, policy_applied, trust_score_before, trust_score_after
- Storage: Append-only Elasticsearch with hash-chained entries

**Request Validation**:
- Input validation: Schema-based (JSON Schema)
- Output validation: Schema-based
- Sanitization: Applied to all inputs/outputs

#### API Categories

**Subject Management APIs**:
- POST /subjects - Register new subject
- GET /subjects/{id} - Retrieve subject details
- PUT /subjects/{id}/capabilities - Update capabilities
- DELETE /subjects/{id} - Deactivate subject

**Artifact APIs**:
- POST /artifacts - Create artifact
- GET /artifacts/{id} - Read artifact
- PUT /artifacts/{id} - Update artifact
- POST /artifacts/{id}/verify - Verify artifact integrity
- GET /artifacts/{id}/traceability - Get traceability chain

**Boundary APIs**:
- POST /boundaries/{boundary_id}/cross - Request boundary crossing
- GET /boundaries/{boundary_id}/policy - Retrieve boundary policy
- POST /boundaries/{boundary_id}/validate - Validate crossing requirements

**Policy APIs**:
- POST /policies - Create policy
- GET /policies/{id} - Retrieve policy
- PUT /policies/{id} - Update policy
- POST /policies/evaluate - Evaluate policy for decision

**Audit APIs**:
- GET /audit/logs - Query audit logs
- GET /audit/subject/{id} - Get subject audit trail
- GET /audit/artifact/{id} - Get artifact audit trail

---

## PART 3: SECURITY MECHANISMS

### 3.1 Policy Architecture

**Policy Categories**:

1. **Access Control Policies** - Who can access what resources under what conditions
2. **Data Protection Policies** - How data must be protected throughout its lifecycle
3. **Audit Policies** - What must be logged and how audit trails are maintained

**Policy Structure** (YAML):
```yaml
policy:
  metadata:
    policy_id: "POLICY-XXX-001"
    version: "1.0.0"
    created_by: "policy_authority_subject_id"
    effective_date: "2026-01-14"
    expiration_date: "2027-01-14"
  
  scope:
    subjects: ["analyst", "architect"]  # Subject types or specific IDs
    resources: ["artifact:PRD", "artifact:FRD"]  # Resource types or specific IDs
    actions: ["read", "write"]  # Action types
  
  rules:
    - rule_id: "RULE-001"
      effect: "permit"  # or "deny"
      conditions:
        - attribute: "subject.trust_score"
          operator: ">="
          value: 0.5
        - attribute: "resource.classification"
          operator: "in"
          value: ["public", "internal"]
      obligations:
        - action: "log_access"
        - action: "notify_owner"
  
  default_decision: "deny"  # Zero Trust default
  
  audit:
    log_evaluations: true
    log_decisions: true
```

**Policy Evaluation Order**:
1. Collect all applicable policies for the request
2. Evaluate each policy's conditions against request context
3. Apply combining algorithm (deny-overrides by default)
4. Apply obligations (logging, notifications)
5. Return final decision (PERMIT or DENY)

**Policy Decision Point (PDP)**:
- Technology: Open Policy Agent (OPA)
- Language: Rego
- Evaluation: Real-time, no caching
- Context Providers: Subject info, resource info, trust scores, environment attributes

### 3.2 Cryptographic Mechanisms

**Hash Functions**:
- Algorithm: SHA-256
- Purpose: Artifact integrity, traceability chain linking
- Usage: Hash(content) for integrity, Hash(content + parent_hashes) for chain

**Digital Signatures**:
- Algorithm: Ed25519 (elliptic curve)
- Purpose: Non-repudiation, attribution
- Key Management: Subject-specific key pairs, private keys in secure vault
- Usage: Sign(hash, private_key) for all artifact creations/modifications

**Token-Based Authentication**:
- Format: JWT (JSON Web Token)
- Signature: Ed25519
- Claims: subject_id, capabilities, expiration, issuer
- Validation: Signature check, expiration check, issuer check

**Audit Chain**:
- Structure: Hash-linked entries (blockchain-inspired)
- Entry Format: {timestamp, event, subject, hash_previous_entry}
- Integrity: Chain_hash = Hash(current_entry + previous_chain_hash)

### 3.3 Trust Scoring Model

**Trust Score Attributes**:
- Range: 0.0 (no trust) to 1.0 (full trust)
- Initial: 0.0 for all new subjects (zero trust)
- Dynamic: Updated based on behavior

**Trust Score Calculation**:
```
trust_score = weighted_average(
  policy_compliance_score,    # 40%
  artifact_quality_score,     # 30%
  verification_success_rate,  # 20%
  time_since_last_violation   # 10%
)
```

**Trust Decay**:
- Continuous decay: -0.01 per day of inactivity
- Violation decay: -0.2 per policy violation
- Requires re-verification after extended inactivity

**Trust Score Impact on Access**:
- < 0.3: Access denied to all critical resources
- 0.3-0.5: Access to read-only, non-critical resources
- 0.5-0.7: Normal access
- 0.7-0.9: Elevated access
- > 0.9: Privileged access (with continuous monitoring)

### 3.4 Threat Model

**STRIDE Categories Applied**:

| Threat | ZT-AISDLC Mitigation |
|--------|---------------------|
| **Spoofing** | Subject identity verification with Ed25519 at every boundary |
| **Tampering** | Artifact integrity hashing (SHA-256) and signature verification |
| **Repudiation** | Comprehensive audit logging with hash-chained entries |
| **Information Disclosure** | Policy-based access control (ABAC) with least privilege |
| **Denial of Service** | Rate limiting, resource quotas per subject |
| **Elevation of Privilege** | Capability-based access, continuous verification |

**AI-Specific Threats**:

| AI Threat | ZT-AISDLC Mitigation |
|-----------|---------------------|
| **Hallucination** | Verification protocols, source attestation, multi-subject consensus |
| **Prompt Injection** | Input validation, sandboxed execution, output sanitization |
| **Model Manipulation** | Model integrity verification, signed model artifacts |
| **Data Poisoning** | Training data provenance tracking, data integrity checks |
| **Output Manipulation** | Output verification, cryptographic signing of outputs |
| **Capability Leakage** | Explicit capability bounds, continuous monitoring |

**Federated/Edge-Specific Threats**:

| Threat | ZT-AISDLC Mitigation |
|--------|---------------------|
| **Node Compromise** | Distributed trust scoring, cross-node verification |
| **Network Partition** | Local policy enforcement, eventual consistency reconciliation |
| **Model Poisoning** | Model integrity verification across nodes |
| **Privilege Escalation** | Least privilege per node, capability isolation |
| **Audit Log Tampering** | Hash-chained logs, distributed audit aggregation |

---

## PART 4: FEDERATED & EDGE AI CONSIDERATIONS

### 4.1 Federated Trust Model

**Challenges in Federated Environments**:
1. No single point of trust authority
2. Network partitions may isolate edge nodes
3. Edge nodes are resource-constrained
4. Local policy enforcement required
5. Trust decisions must propagate across federation

**ZT-AISDLC Federated Solutions**:

**Distributed Trust Establishment**:
- Method: Mutual attestation between nodes
- Requirements: Device identity verification, software integrity check, policy version validation
- Conflict Resolution: Majority consensus with cloud arbitration

**Local Policy Enforcement**:
- Edge nodes cache policies locally
- Policy updates propagated from cloud
- Local PEP enforces cached policies even when disconnected
- Policy version tracking with reconciliation on reconnect

**Cross-Node Verification**:
- Artifacts verified on multiple nodes
- Multi-signature requirements for critical operations
- Distributed hash verification

**Trust Propagation**:
- Trust scores synchronized across nodes
- Edge node trust scores aggregated to cloud
- Cloud broadcasts trust score updates
- Eventual consistency model

### 4.2 Edge-Specific Security

**Resource Constraints on Edge**:
- Limited compute (1-4 vCPU)
- Limited memory (1-4GB RAM)
- Limited storage (10-50GB)
- Intermittent connectivity

**Lightweight Enforcement**:
- Optimized policy evaluation (<50ms latency)
- Compressed policy bundles
- Local caching of frequent decisions
- Simplified cryptographic operations (Ed25519 over RSA)

**Edge Security Model**:
```yaml
edge_security:
  trust_establishment:
    method: "mutual_attestation"
    requirements:
      - device_identity_verification
      - software_integrity_check
      - policy_version_validation
  
  communication_security:
    channel: "mutually_authenticated_TLS"
    verification: "continuous"
    fallback: "local_enforcement_mode"
  
  data_protection:
    at_rest: "encrypted_with_local_key"
    in_transit: "end_to_end_encrypted"
    processing: "secure_enclave_when_available"
  
  policy_enforcement:
    primary: "local_PEP"
    policy_cache: "compressed_OPA_bundle"
    update_frequency: "hourly"
    offline_mode: "enforce_cached_policies"
```

### 4.3 Communication Patterns

**Cloud-Edge Communication**:
- Policy Distribution: Cloud → Edge (push)
- Trust Score Updates: Edge → Cloud (periodic sync)
- Audit Log Aggregation: Edge → Cloud (batched upload)
- Artifact Verification: Edge → Cloud (on-demand)

**Edge-Edge Communication**:
- Artifact Exchange: Peer-to-peer with verification
- Trust Score Sharing: Gossip protocol
- Cross-Verification: Explicit verification requests

---

## PART 5: RESEARCH METHODOLOGY (VIRTUAL LABORATORY)

### 5.1 Virtual Laboratory Architecture

**Hardware Platform**:
- GPU: Nvidia RTX 4000 Ada Generation (20GB VRAM)
- CPU: 16+ cores (AMD Ryzen 9 / Intel i9)
- RAM: 64GB DDR4/DDR5
- Storage: 1TB NVMe SSD
- OS: Ubuntu 22.04 LTS or Windows 11 with WSL2

**Virtual Federated Edge Simulation**:
- **Cloud Node** (1): OPA policy server, PostgreSQL metadata store, Elasticsearch audit log, Prometheus monitoring (8GB RAM, 4 vCPU)
- **Edge Node 1** (High-resource): vLLM with Llama 3 8B, FastAPI gateway, Redis cache (4GB RAM, 2 vCPU, GPU)
- **Edge Node 2** (Medium-resource): Ollama with CodeLlama 7B, FastAPI gateway, SQLite cache (2GB RAM, 1 vCPU, GPU)
- **Edge Node 3** (Low-resource): Ollama with TinyLlama 1.1B, FastAPI gateway, no cache (1GB RAM, 1 vCPU, CPU-only)
- **Edge Node 4** (Specialized): vLLM with DeepSeek Coder 6.7B, FastAPI gateway (4GB RAM, 2 vCPU, GPU)
- **Edge Node 5** (Verification): Ollama with StarCoder 1B, FastAPI gateway (2GB RAM, 1 vCPU)

**Why This is Defendable Research**:
- Real AI models (not mocked responses)
- Real security policies (OPA Rego)
- Real cryptography (Ed25519, SHA-256)
- Real distributed systems (Docker Compose orchestration)
- Reproducible (fully containerized, documented model versions)
- Statistical rigor (multiple runs, comparative evaluation)

### 5.2 AI Models Used (All Open-Source)

| Model | Purpose | Size | Hardware | Quantization |
|-------|---------|------|----------|--------------|
| Llama 3 8B Instruct | General coding assistant | 8B params | GPU (8GB VRAM) | 4-bit GPTQ |
| CodeLlama 7B | Code generation | 7B params | GPU (6GB VRAM) | 4-bit GPTQ |
| DeepSeek Coder 6.7B | Advanced code generation | 6.7B params | GPU (6GB VRAM) | 4-bit AWQ |
| StarCoder 1B | Fast code completion | 1B params | CPU or GPU | FP16 |
| TinyLlama 1.1B | Resource-constrained testing | 1.1B params | CPU-only | INT8 |

### 5.3 Research Questions

| RQ | Question | Evaluation Method |
|----|----------|-------------------|
| RQ1 | How can Zero Trust principles be adapted for federated edge AI SDLC? | Framework design, federated architecture |
| RQ2 | What is the performance overhead of Zero Trust enforcement on edge nodes? | Multi-node simulation, latency measurement |
| RQ3 | How effective is cryptographic traceability for artifact integrity in federated scenarios? | Tampering detection experiments across nodes |
| RQ4 | What edge-specific AI threats exist in SDLC, and can ZT mitigate them? | Threat modeling, attack simulation |
| RQ5 | How does ZT-AISDLC compare to baseline approaches? | Comparative experiments vs Microsoft SDL and NIST SSDF |

### 5.4 Experimental Design (6 Experiments)

**EXP-1: Performance Overhead Analysis**
- Measure: API latency, CPU/memory usage, throughput
- Scenarios: With/without ZT enforcement across edge nodes
- Metrics: P50/P95/P99 latency, resource utilization
- Expected: <50ms overhead on edge nodes

**EXP-2: Artifact Integrity Verification**
- Measure: Tampering detection rate, false positive rate
- Scenarios: Inject tampering in artifacts across nodes
- Metrics: Detection accuracy, time to detect
- Expected: 100% detection for hash-based integrity

**EXP-3: Threat Detection & Mitigation**
- Measure: Threat coverage, mitigation effectiveness
- Scenarios: Simulate STRIDE + AI-specific threats
- Metrics: Threats detected, mitigated, response time
- Expected: >95% coverage of cataloged threats

**EXP-4: Trust Score Dynamics**
- Measure: Trust score accuracy, convergence time
- Scenarios: Benign vs malicious subject behavior
- Metrics: Trust score separation, false positive/negative rate
- Expected: >0.3 separation between benign/malicious

**EXP-5: Federated Policy Consistency**
- Measure: Policy propagation time, consistency across nodes
- Scenarios: Policy updates with network partitions
- Metrics: Propagation latency, consistency after heal
- Expected: <5 second propagation, eventual consistency

**EXP-6: Comparative Evaluation**
- Baselines: Microsoft SDL, NIST SSDF (no ZT enforcement)
- Metrics: Security coverage, artifact integrity, auditability
- Expected: ZT-AISDLC superior in integrity and auditability

### 5.5 Data Sources (Real, Open-Source)

**Real Codebases**:
- FastAPI (Python, ~50K LoC)
- Ansible (Python, ~500K LoC)
- Express.js (JavaScript, ~10K LoC)
- scikit-learn (Python, ~300K LoC)

**Vulnerability Datasets**:
- CVE database (for threat modeling)
- CWE taxonomy (for weakness categorization)
- Real vulnerability reports from GitHub Security Advisories

### 5.6 Statistical Analysis Plan

**Descriptive Statistics**:
- Mean, median, standard deviation for all metrics
- Percentile distributions (P50, P95, P99) for latency

**Inferential Statistics**:
- Paired t-tests for before/after comparisons
- ANOVA for multi-group comparisons (across AI models)
- Chi-square tests for categorical outcomes (detection rates)

**Effect Size**:
- Cohen's d for continuous metrics
- Odds ratios for binary outcomes

**Significance Level**: α = 0.05
**Power Analysis**: Target power = 0.8

---

## PART 6: IMPLEMENTATION DETAILS

### 6.1 Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| AI Inference | vLLM, Ollama | Run local LLMs with GPU acceleration |
| API Gateway | FastAPI + Kong | Zero Trust enforcement layer |
| Policy Engine | Open Policy Agent (OPA) | ABAC policy evaluation (Rego language) |
| Database | PostgreSQL 15 | Artifact metadata storage |
| Audit Logging | Elasticsearch + Fluentd | Immutable audit trail |
| Monitoring | Prometheus + Grafana | Performance metrics, resource usage |
| Containerization | Docker + Kubernetes (kind) | Multi-node simulation |
| Cryptography | PyNaCl (libsodium) | Ed25519 signatures, SHA-256 hashing |
| Code Versioning | GitLab CE (self-hosted) | Real git operations |
| Data Analysis | Python (pandas, scikit-learn, scipy) | Statistical analysis |

### 6.2 Directory Structure

```
ZT-AISDLC/
├── README.md                     # Framework overview & architecture
├── GUIDE.md                      # Beginner-friendly usage guide
├── ZT-AISDLC_INIT.md            # Initialization protocol
├── VIRTUAL_LAB_RESEARCH_PLAN.md # Complete 18-week research plan
├── QUICKSTART_VIRTUAL_LAB.md    # GPU-based virtual lab setup
├── DOCUMENTATION_INDEX.md       # Documentation guide
│
├── subjects/                     # Zero Trust Subject Definitions
│   ├── README.md                 # Subject concept explanation
│   ├── subject-schema.yaml       # Subject definition schema
│   ├── analyst-subject.yaml      # Requirements analyst
│   ├── architect-subject.yaml    # System architect
│   ├── developer-subject.yaml    # Code developer
│   ├── verifier-subject.yaml     # Independent verifier
│   └── policy-authority-subject.yaml  # Policy management
│
├── trust-boundaries/             # Trust Boundary Definitions
│   ├── README.md                 # Trust boundary concept
│   ├── boundary-schema.yaml      # Boundary definition schema
│   ├── requirements-boundary.yaml
│   ├── design-boundary.yaml
│   ├── implementation-boundary.yaml
│   ├── verification-boundary.yaml
│   └── deployment-boundary.yaml
│
├── artifacts/                    # Security-Critical Artifact Templates
│   ├── README.md                 # Artifact concept explanation
│   ├── artifact-schema.yaml      # Artifact security envelope schema
│   ├── frd/                      # Functional Requirements Documents
│   ├── srd/                      # System Requirements Documents
│   └── verification/             # Verification Reports
│
├── api-specifications/           # API Enforcement Layer
│   ├── README.md                 # API security model
│   └── api-security-schema.yaml  # API security specification schema
│
├── policies/                     # Security Policies
│   └── README.md                 # Policy architecture
│
├── threat-model/                 # Threat Model Resources
│   ├── README.md                 # Threat modeling approach
│   ├── threat-taxonomy.yaml      # STRIDE + AI-specific threats
│   └── mitigation-catalog.yaml   # Threat-control mappings
│
└── experiment/                   # Virtual Laboratory
    ├── docker-compose.yml        # Multi-node orchestration
    ├── config/                   # Configuration files
    ├── data/                     # Real datasets
    ├── results/                  # Experimental results
    └── src/                      # Experiment code
        ├── experiment_a_performance.py
        ├── experiment_b_integrity.py
        ├── experiment_c_threats.py
        └── zt_gateway/           # ZT API Gateway implementation
```

### 6.3 Initialization Protocol

**Phase 1: Security Context Establishment**
1. Initialize Policy Authority with Ed25519 key pair
2. Initialize PDP with default deny policy
3. Initialize audit system with genesis hash entry
4. Verify Policy Authority can authenticate

**Phase 2: Subject Provisioning**
1. Register subject types (analyst, architect, developer, verifier)
2. For each subject: Generate Ed25519 key pair, create identity token, register with PDP
3. Initialize trust scores to 0.5 (neutral)

**Phase 3: Trust Boundary Setup**
1. Define boundary policies in OPA
2. Configure API endpoints for each boundary
3. Verify boundary crossing protocol

**Phase 4: Artifact Storage Setup**
1. Initialize artifact metadata database (PostgreSQL)
2. Configure artifact integrity verification
3. Setup traceability chain tracking

**Phase 5: Audit System Activation**
1. Initialize hash-chained audit log (Elasticsearch)
2. Verify audit entries are recorded
3. Test audit query APIs

### 6.4 API Endpoint Examples

**Subject Authentication**:
```
POST /auth/login
Request: {subject_id, signature(challenge)}
Response: {access_token (JWT), expires_at}
```

**Artifact Creation**:
```
POST /artifacts
Headers: {Authorization: Bearer <token>}
Request: {
  artifact_type: "PRD",
  content: "<markdown content>",
  classification: "internal",
  parent_artifacts: []
}
Response: {
  artifact_id: "ART-PRD-001-v1.0",
  integrity_hash: "sha256:abc123...",
  created_at: "2026-01-21T12:00:00Z"
}
```

**Boundary Crossing**:
```
POST /boundaries/design/cross
Headers: {Authorization: Bearer <token>}
Request: {
  source_boundary: "requirements",
  required_artifacts: ["ART-FRD-001"]
}
Response: {
  decision: "PERMIT",
  conditions: ["SRD must be completed within 7 days"],
  trust_score_updated: 0.52
}
```

**Policy Evaluation**:
```
POST /policies/evaluate
Headers: {Authorization: Bearer <token>}
Request: {
  subject_id: "zt-subject-developer-001",
  resource_id: "ART-CODE-001",
  action: "write"
}
Response: {
  decision: "PERMIT",
  policies_applied: ["POLICY-DEV-001"],
  obligations: ["log_access", "verify_after_write"]
}
```

---

## PART 7: COMPARATIVE ANALYSIS

### 7.1 Baseline Approaches

**Microsoft Security Development Lifecycle (SDL)**:
- Focus: Integrate security into traditional SDLC
- Trust Model: Implicit trust in developers
- Enforcement: Manual security gates
- Auditability: Optional logging
- ZT-AISDLC Advantage: Continuous verification, mandatory audit, cryptographic integrity

**NIST Secure Software Development Framework (SSDF)**:
- Focus: Software supply chain security
- Trust Model: Role-based access control
- Enforcement: Process-based
- Auditability: Recommended, not enforced
- ZT-AISDLC Advantage: API-level enforcement, zero trust subjects, hash-linked traceability

### 7.2 Differentiation Matrix

| Feature | Microsoft SDL | NIST SSDF | ZT-AISDLC |
|---------|--------------|-----------|-----------|
| Trust Model | Developer trust | Role-based trust | Zero trust (continuous verification) |
| Enforcement | Manual gates | Process compliance | API-level policy enforcement |
| Identity | Username/password | RBAC credentials | Cryptographic identity (Ed25519) |
| Audit | Optional | Recommended | Mandatory hash-chained logs |
| Integrity | Checksums | Signatures (optional) | Mandatory SHA-256 + Ed25519 |
| Traceability | Requirements IDs | Informal links | Cryptographic hash chains |
| AI Agents | Not addressed | Not addressed | Zero trust subjects with capabilities |
| Federated/Edge | Not addressed | Not addressed | Distributed trust, local enforcement |
| Policy Language | Prose | Prose | Formal (OPA Rego) |
| Verification | Manual review | Process audit | Independent verifier subject |

### 7.3 Novelty Claims

1. **First Zero Trust model for AI SDLC** - No prior work applies ZT principles to AI-assisted development
2. **First federated edge AI governance framework** - No existing framework addresses edge AI with resource constraints
3. **First cryptographic traceability for SDLC artifacts** - Hash-linked chains for tamper-proof audit
4. **First API-level enforcement for SDLC** - All interactions mediated through policy-aware APIs
5. **First formal subject model for AI agents** - AI agents as untrusted principals with capabilities
6. **First distributed trust boundary architecture** - Security perimeters for federated AI environments

---

## PART 8: EVALUATION CRITERIA

### 8.1 Security Completeness

**Metrics**:
- SDLC phase coverage (5/5 phases covered?)
- Threat coverage (% of STRIDE + AI threats addressed)
- Control coverage (% of mitigations implemented)

**Validation**:
- Framework covers all 5 SDLC phases with trust boundaries
- Threat taxonomy includes 25+ threats (STRIDE + AI-specific)
- Each threat mapped to specific mitigation control

### 8.2 Trust Model Soundness

**Metrics**:
- Consistency of zero trust application
- No implicit trust assumptions
- Continuous verification at all boundaries

**Validation**:
- All subjects start with zero trust (trust_score = 0.0)
- Every API call requires policy evaluation
- No bypass paths exist

### 8.3 Policy Expressiveness

**Metrics**:
- Can policies express all required constraints?
- Policy evaluation correctness
- Policy conflict detection

**Validation**:
- OPA Rego can express ABAC policies
- Policy evaluation unit tests pass
- Conflict resolution algorithm (deny-overrides)

### 8.4 Enforcement Coverage

**Metrics**:
- % of interaction points with enforcement
- Bypass possibility
- Enforcement correctness

**Validation**:
- 100% of subject actions go through API enforcement
- No direct database access allowed
- Enforcement correctness tests pass

### 8.5 Auditability

**Metrics**:
- % of security events logged
- Audit log integrity
- Forensic capability

**Validation**:
- All API calls logged with full context
- Hash-chained audit log (integrity verified)
- Audit queries can reconstruct event sequences

---

## PART 9: LIMITATIONS & FUTURE WORK

### 9.1 Current Limitations

**Virtual Laboratory Constraints**:
- Single-machine simulation (not true distributed system)
- Limited scale (6 nodes, not 100s)
- Controlled environment (not real production chaos)

**Model Limitations**:
- Trust score calculation is heuristic-based
- Policy conflicts resolved by simple algorithm
- No machine learning for anomaly detection (yet)

**Implementation Limitations**:
- Prototype implementation (not production-hardened)
- No formal verification of security properties
- Limited performance optimization

### 9.2 Future Research Directions

**Advanced Trust Scoring**:
- Machine learning-based trust models
- Behavioral anomaly detection
- Cross-node trust correlation

**Formal Verification**:
- Formal proof of security properties
- Model checking for policy conflicts
- Theorem proving for traceability invariants

**Scalability Enhancements**:
- Hierarchical policy federation
- Distributed policy evaluation
- Blockchain-based audit logs

**AI Model Integration**:
- Fine-tuned AI models for security analysis
- Automated threat modeling with LLMs
- AI-assisted policy generation

**Production Deployment**:
- Performance optimization
- Hardened implementation
- Real-world case studies

---

## PART 10: GLOSSARY

**ABAC (Attribute-Based Access Control)**: Access control model based on attributes of subjects, resources, and environment rather than fixed roles.

**Artifact**: A security-critical document or code asset with integrity protection and traceability.

**Attestation**: Cryptographic assertion by a verifier subject that an artifact meets security requirements.

**Boundary Crossing**: Transition between trust boundaries requiring policy evaluation.

**Capability**: Explicit permission granted to a subject to perform specific actions on resources.

**Chain Hash**: Cryptographic hash linking an artifact to its parent artifacts for traceability.

**Ed25519**: Elliptic curve digital signature algorithm used for subject identity and artifact signing.

**Federated AI**: AI system distributed across multiple autonomous nodes without centralized control.

**Integrity Hash**: SHA-256 hash of artifact content ensuring tampering is detected.

**OPA (Open Policy Agent)**: Policy engine that evaluates policies written in Rego language.

**PDP (Policy Decision Point)**: Component that evaluates access requests against policies.

**PEP (Policy Enforcement Point)**: Component that enforces policy decisions (API gateway).

**Rego**: Policy language used by OPA for expressing ABAC policies.

**SHA-256**: Cryptographic hash function producing 256-bit hash for integrity verification.

**Subject**: An entity (human or AI) requesting access to resources; untrusted by default.

**Traceability Chain**: Hash-linked sequence of artifacts showing parent-child relationships.

**Trust Boundary**: Security perimeter around SDLC phase requiring verification to cross.

**Trust Score**: Dynamic metric (0.0-1.0) representing current trustworthiness of a subject.

**Zero Trust**: Security model assuming no entity is trusted by default; continuous verification required.

---

## PART 11: QUICK REFERENCE

### Key Design Decisions

1. **Subjects, not Agents** - Reconceptualize AI agents as untrusted principals
2. **Boundaries, not Workflows** - Reconceptualize SDLC phases as security perimeters
3. **Artifacts as Trust Anchors** - Reconceptualize documents as cryptographically protected
4. **APIs as Enforcement Surface** - All interactions mediated through policy-aware APIs
5. **Ed25519 for Identity** - Lightweight elliptic curve signatures for subjects
6. **SHA-256 for Integrity** - Standard cryptographic hashing for artifacts
7. **OPA for Policies** - Industry-standard policy engine with Rego language
8. **Hash Chains for Audit** - Blockchain-inspired immutable audit logs
9. **Zero Initial Trust** - All subjects start with trust_score = 0.0
10. **Federated by Design** - Distributed trust, local enforcement, eventual consistency

### Critical Security Properties

- **Confidentiality**: ABAC access control, TLS 1.3 encryption
- **Integrity**: SHA-256 hashing, Ed25519 signatures
- **Availability**: Rate limiting, resource quotas
- **Non-Repudiation**: Digital signatures, hash-chained audit logs
- **Auditability**: Comprehensive logging at every API call
- **Traceability**: Hash-linked artifact chains

### Framework Values

- **Security Over Productivity** - Framework prioritizes security governance over automation
- **Explicit Over Implicit** - All permissions, trust, and policies are explicit
- **Verification Over Trust** - Continuous verification, not initial authentication
- **Enforcement Over Documentation** - Policies are enforced by APIs, not just documented
- **Traceability Over Convenience** - All actions traceable even if adds overhead

---

## DOCUMENT END

**Total Framework Size**: ~2000 lines of YAML schemas, ~5000 lines of documentation, ~3000 lines of Python implementation

**Research Timeline**: 18 weeks (Jan-May 2026)

**Expected Contributions**: 6 peer-reviewable contributions (federated ZT model, distributed boundaries, lightweight enforcement, cryptographic traceability, edge AI threat taxonomy, virtual lab methodology)

**Defense Readiness**: Framework designed for rigorous thesis defense with quantitative experiments and comparative evaluation

---

*This master document provides complete context for understanding the ZT-AISDLC framework as a whole. It consolidates all architectural components, security mechanisms, research methodology, and implementation details into a single comprehensive reference suitable for NotebookLM analysis.*
