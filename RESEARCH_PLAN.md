# Master's Thesis Research Plan

## Zero Trust–Oriented AI Software Development Life Cycle Framework: A Defendable Research and Experiment Design

> **Document Type**: Research Methodology & Experiment Design  
> **Target**: Master's Thesis  
> **Created**: January 2026  
> **Framework Reference**: ZT-AISDLC v2.0.0-research

---

## Executive Summary

This document provides a comprehensive, step-by-step research plan for conducting a **defendable Master's thesis** using the ZT-AISDLC framework. The plan emphasizes:

1. **Reproducibility** through open-source data and tools
2. **Rigor** through established research methodologies
3. **Validity** through multiple evaluation approaches
4. **Novelty** through clearly articulated contributions
5. **Defensibility** through threat-to-validity analysis

---

# PART 1: RESEARCH FOUNDATION

## 1.1 Research Problem Definition

### Core Research Problem

> **Traditional AI-assisted SDLC frameworks prioritize productivity over security, creating governance gaps when AI agents operate with privileged access to codebases. Zero Trust principles ("Never Trust, Always Verify") have not been systematically applied to AI agent governance in software development.**

### Research Gap Analysis

| Gap ID | Gap Description | Evidence | Framework Solution |
|--------|-----------------|----------|-------------------|
| GAP-1 | No Zero Trust framework for AI SDLC | Literature review (AISDLC, BMAD focus on productivity) | ZT-AISDLC subjects with cryptographic identity |
| GAP-2 | No API-centric enforcement for AI agents | Existing tools lack API-level governance | API Gateway as PEP |
| GAP-3 | No formal trust boundaries in AI SDLC | Workflows are process-centric, not security-centric | Trust boundary model |
| GAP-4 | No AI-specific threat model for SDLC | STRIDE doesn't cover hallucination, prompt injection | Extended threat taxonomy |
| GAP-5 | No federated/edge considerations | Existing frameworks assume centralized deployment | Distributed trust model |

### Research Questions

| RQ ID | Research Question | Type | Evaluation Method |
|-------|-------------------|------|-------------------|
| **RQ1** | How can Zero Trust principles be systematically applied to AI-assisted SDLC? | Design | Framework analysis, expert review |
| **RQ2** | How effective is API-level enforcement for AI agent governance? | Empirical | Simulation experiments |
| **RQ3** | How effective is cryptographic traceability for artifact integrity? | Empirical | Tampering detection experiments |
| **RQ4** | What AI-specific threats exist in SDLC, and how can they be mitigated? | Design + Empirical | Threat modeling, attack simulation |
| **RQ5** | How does the framework perform in federated/edge deployment scenarios? | Empirical | Multi-node simulation |

---

## 1.2 Research Objectives

### Primary Objective
Design, implement, and evaluate a Zero Trust–oriented AI SDLC framework with API-level enforcement for federated and edge AI systems.

### Specific Objectives (SMART Goals)

| Obj ID | Objective | Measurable Outcome | Timeline |
|--------|-----------|-------------------|----------|
| **O1** | Define Zero Trust subject model for AI agents | Subject schema with 5+ subject types defined | Week 2 |
| **O2** | Define trust boundary model for SDLC phases | 5 boundary specifications with entry/exit policies | Week 3 |
| **O3** | Design API enforcement layer | API security schema with authentication, authorization, audit | Week 4 |
| **O4** | Extend threat model with AI-specific threats | 20+ threats cataloged with mitigations | Week 5 |
| **O5** | Implement simulation environment | Working prototype with measurable metrics | Week 8 |
| **O6** | Execute and analyze experiments | 5 experiments with statistical analysis | Week 12 |
| **O7** | Document findings in thesis | Complete thesis draft | Week 16 |

---

## 1.3 Novelty and Contribution Statement

### Primary Contributions

| Contribution | Novelty Claim | Validation Method |
|--------------|---------------|-------------------|
| **C1**: Zero Trust Subject Model for AI Agents | First formal model treating AI agents as untrusted principals with cryptographic identity | Comparison with existing AI SDLC frameworks |
| **C2**: Trust Boundary Model for SDLC | First security-perimeter approach to SDLC phase transitions | Security analysis, expert validation |
| **C3**: API-Level Enforcement Architecture | First comprehensive API-centric security for AI governance | Prototype implementation, effectiveness testing |
| **C4**: Cryptographic Traceability as Security Control | Using hash-linked chains as active security (not just compliance) | Integrity verification experiments |
| **C5**: AI-Specific Threat Taxonomy | Extension of STRIDE for AI behaviors (hallucination, prompt injection) | Coverage analysis against OWASP LLM Top 10 |
| **C6**: Federated/Edge Trust Model | Zero Trust SDLC for distributed deployments | Multi-node simulation experiments |

---

# PART 2: RESEARCH METHODOLOGY

## 2.1 Research Design

### Mixed-Methods Approach

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        RESEARCH DESIGN FRAMEWORK                        │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐              │
│  │   PHASE 1    │    │   PHASE 2    │    │   PHASE 3    │              │
│  │   Design     │───▶│  Implement   │───▶│   Evaluate   │              │
│  │  Research    │    │  & Simulate  │    │  & Analyze   │              │
│  └──────────────┘    └──────────────┘    └──────────────┘              │
│        │                   │                   │                        │
│        ▼                   ▼                   ▼                        │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐              │
│  │ Qualitative  │    │ Quantitative │    │    Mixed     │              │
│  │  Analysis    │    │  Experiments │    │  Analysis    │              │
│  └──────────────┘    └──────────────┘    └──────────────┘              │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Research Phases

| Phase | Duration | Methods | Outputs |
|-------|----------|---------|---------|
| **Phase 1**: Framework Analysis | Weeks 1-4 | Design science, literature review | Framework documentation, gap analysis |
| **Phase 2**: Implementation | Weeks 5-8 | Prototyping, simulation development | Working simulation environment |
| **Phase 3**: Experimentation | Weeks 9-12 | Controlled experiments | Raw data, metrics |
| **Phase 4**: Analysis & Writing | Weeks 13-16 | Statistical analysis, synthesis | Thesis document |

---

## 2.2 Phase 1: Framework Analysis (Weeks 1-4)

### Week 1: Literature Review

#### Step 1.1: Systematic Literature Search

**Search Strategy:**
```yaml
databases:
  - IEEE Xplore
  - ACM Digital Library
  - SpringerLink
  - arXiv (cs.SE, cs.CR)
  - Google Scholar

search_terms:
  primary:
    - "Zero Trust architecture" AND "software development"
    - "AI assisted development" AND "security"
    - "LLM agents" AND "SDLC"
  secondary:
    - "API security" AND "governance"
    - "artifact integrity" AND "traceability"
    - "federated learning" AND "trust"

inclusion_criteria:
  - Published 2019-2026
  - Peer-reviewed (or high-quality preprints)
  - English language
  - Relevance to AI SDLC or Zero Trust

exclusion_criteria:
  - Opinion pieces without methodology
  - Non-security focused AI SDLC papers
  - Duplicate publications
```

**Expected Output**: Literature matrix with 50-100 papers categorized by topic.

#### Step 1.2: Gap Analysis Documentation

Create a structured gap analysis table comparing:
- Existing AI SDLC frameworks (AISDLC, BMAD, Spec-Kit)
- Zero Trust implementations (NIST SP 800-207, Google BeyondCorp)
- Security frameworks (OWASP SAMM, Microsoft SDL)

### Week 2: Framework Component Analysis

#### Step 2.1: Map Components to NIST SP 800-207

| ZT-AISDLC Component | NIST ZTA Tenet | Implementation Evidence |
|---------------------|----------------|------------------------|
| Subject Identity | "All data sources and computing services are considered resources" | `subjects/*.yaml` |
| Trust Boundary | "Access is granted on a per-session basis" | `trust-boundaries/*.yaml` |
| API Enforcement | "Access to resources is determined by dynamic policy" | `api-specifications/*.yaml` |
| Audit Logging | "Enterprise monitors and measures the integrity and security posture" | Audit schema |

#### Step 2.2: Validate YAML Schemas

```bash
# Use open-source JSON Schema validator
# Tools: ajv-cli, jsonschema (Python), Ajv (JavaScript)

# Example validation script
for schema in subjects/subject-schema.yaml artifacts/artifact-schema.yaml; do
  for instance in subjects/*.yaml artifacts/*.yaml; do
    validate-yaml $schema $instance
  done
done
```

### Week 3: Threat Model Validation

#### Step 3.1: STRIDE Coverage Analysis

Compare `threat-model/threat-taxonomy.yaml` against:
1. STRIDE methodology (Microsoft)
2. OWASP LLM Top 10 (2023/2024)
3. MITRE ATT&CK for Enterprise
4. Academic AI threat literature

**Coverage Matrix Template:**

| Threat Source | Category | ZT-AISDLC Coverage | Gap? |
|---------------|----------|-------------------|------|
| STRIDE | Spoofing | THREAT-S-001, S-002, S-003 | No |
| STRIDE | Tampering | THREAT-T-001 to T-004 | No |
| OWASP LLM | Prompt Injection | THREAT-AI-003, AI-004 | No |
| OWASP LLM | Insecure Output Handling | THREAT-AI-002 | Partial |
| ... | ... | ... | ... |

#### Step 3.2: Mitigation Completeness Check

Verify every threat has at least one mitigation:
```yaml
verification:
  for_each_threat_in: "threat-taxonomy.yaml"
  check: "exists in mitigation-catalog.yaml mitigates array"
  document: "unmapped threats for gap analysis"
```

### Week 4: Design Rationale Documentation

Document the security rationale for each design decision:

| Decision | Rationale | Alternative Considered | Why Rejected |
|----------|-----------|----------------------|--------------|
| Ed25519 for signatures | Fast, secure, compact signatures | RSA-2048 | Larger signatures, slower |
| ABAC over RBAC | Fine-grained, context-aware access | RBAC | Too coarse for Zero Trust |
| SHA-256 for hashing | Industry standard, collision-resistant | SHA-3 | Less tooling support |
| API Gateway as PEP | Single enforcement point | Distributed PEP | Complexity, consistency |

---

## 2.3 Phase 2: Simulation Environment (Weeks 5-8)

### Week 5-6: Architecture Design

#### Simulation Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    SIMULATION ENVIRONMENT ARCHITECTURE                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    TEST HARNESS (Python/Node.js)                 │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐    │   │
│  │  │ Scenario │  │ Workload │  │  Metric  │  │    Data      │    │   │
│  │  │ Runner   │  │Generator │  │Collector │  │  Exporter    │    │   │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────────┘    │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                    │                                    │
│                                    ▼                                    │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                       API GATEWAY (PEP)                          │   │
│  │              Kong / Express.js / FastAPI                        │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐    │   │
│  │  │   Auth   │  │  Rate    │  │  Input   │  │   Audit      │    │   │
│  │  │  Module  │  │ Limiter  │  │ Validator│  │   Logger     │    │   │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────────┘    │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                    │                                    │
│                                    ▼                                    │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    POLICY DECISION POINT (PDP)                   │   │
│  │              Open Policy Agent (OPA) / Custom                   │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────────────────────┐      │   │
│  │  │ Identity │  │  Trust   │  │     Policy Store          │      │   │
│  │  │ Verifier │  │ Scorer   │  │  (ABAC Rules in Rego)     │      │   │
│  │  └──────────┘  └──────────┘  └──────────────────────────┘      │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                    │                                    │
│                                    ▼                                    │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    RESOURCE LAYER                                │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐  │   │
│  │  │   Artifact   │  │    Trust     │  │      Subject         │  │   │
│  │  │   Storage    │  │  Boundaries  │  │     Registry         │  │   │
│  │  │  (SQLite/    │  │  (State      │  │   (In-memory/        │  │   │
│  │  │   JSON)      │  │   Machine)   │  │    SQLite)           │  │   │
│  │  └──────────────┘  └──────────────┘  └──────────────────────┘  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

#### Technology Stack (Open Source)

| Component | Technology | License | Justification |
|-----------|------------|---------|---------------|
| API Gateway | **FastAPI** (Python) or **Express.js** (Node) | MIT | Fast, well-documented, easy to instrument |
| PDP | **Open Policy Agent (OPA)** | Apache 2.0 | Industry standard, Rego policy language |
| Artifact Storage | **SQLite** + file system | Public Domain | No external dependencies, portable |
| Cryptography | **cryptography** (Python) / **tweetnacl** (JS) | Apache 2.0 / Public Domain | Ed25519, SHA-256 support |
| Audit Logging | **structlog** (Python) / **winston** (Node) | MIT | Structured logging, JSON output |
| Testing | **pytest** / **Jest** | MIT | Standard frameworks |
| Data Analysis | **pandas**, **matplotlib**, **scipy** | BSD | Statistical analysis |

### Week 7: Implementation

#### Step 7.1: Core Components

**Subject Management Module:**
```python
# Pseudocode structure
class SubjectManager:
    def register_subject(subject_definition: dict) -> Subject
    def authenticate(token: str) -> AuthResult
    def get_capabilities(subject_id: str) -> List[Capability]
    def update_trust_score(subject_id: str, delta: float) -> float
```

**Policy Evaluation Module:**
```python
# Integration with OPA
class PolicyEvaluator:
    def evaluate(subject: Subject, action: str, resource: Resource) -> Decision
    def load_policies(policy_dir: str) -> None
    def audit_decision(decision: Decision) -> None
```

**Artifact Storage Module:**
```python
class ArtifactStorage:
    def create(content: bytes, metadata: dict, creator: Subject) -> Artifact
    def read(artifact_id: str, subject: Subject) -> Artifact
    def verify_integrity(artifact_id: str) -> bool
    def verify_chain(artifact_id: str) -> ChainVerificationResult
```

#### Step 7.2: API Endpoints

Implement key endpoints from `api-specifications/`:

| Endpoint | Purpose | Security Controls |
|----------|---------|-------------------|
| `POST /subjects/register` | Register new subject | Policy authority only |
| `POST /subjects/authenticate` | Get authentication token | Public |
| `GET /artifacts/{id}` | Read artifact | ABAC policy check |
| `POST /artifacts` | Create artifact | Capability check, integrity generation |
| `POST /boundaries/{id}/cross` | Request boundary crossing | Entry policy evaluation |
| `POST /attestations` | Create attestation | Verifier capability required |

### Week 8: Test Data Generation

#### Open-Source Data Sources

| Data Type | Source | How to Use |
|-----------|--------|------------|
| Software Requirements | **OpenReq Dataset** (Zenodo) | Extract requirements for FRD artifacts |
| Code Samples | **GitHub Archive** / **CodeSearchNet** | Generate implementation artifacts |
| Security Vulnerabilities | **NVD (National Vulnerability Database)** | Populate threat scenarios |
| API Specifications | **APIs.guru** (OpenAPI directory) | Generate API artifacts |
| Synthetic Workloads | **Custom Generator** | Parameterized request generation |

#### Test Data Schema

```yaml
test_data:
  subjects:
    - 10 analyst subjects (5 legitimate, 5 attackers)
    - 10 architect subjects (5 legitimate, 5 attackers)
    - 10 developer subjects (5 legitimate, 5 attackers)
    - 5 verifier subjects (4 legitimate, 1 attacker)
    - 2 policy authority subjects (1 legitimate, 1 attacker)

  artifacts:
    - 50 PRD artifacts (from OpenReq)
    - 100 FRD artifacts (derived)
    - 100 SRD artifacts (derived)
    - 200 code artifacts (from CodeSearchNet)
    - 50 attestations

  requests:
    - 10,000 legitimate requests
    - 1,000 attack requests (various types)
```

---

## 2.4 Phase 3: Experimentation (Weeks 9-12)

### Experiment Design Matrix

| EXP ID | Research Question | Hypothesis | IV | DV | Controls |
|--------|-------------------|------------|----|----|----------|
| EXP-1 | RQ2 (API enforcement) | H1: API enforcement blocks >95% unauthorized actions | Request type (auth/unauth) | Block rate | Subject type, resource type |
| EXP-2 | RQ3 (Artifact integrity) | H2: Integrity verification detects >99% tampering | Tampering method | Detection rate | Artifact type, hash algorithm |
| EXP-3 | RQ2 (Audit) | H3: Audit system captures >99% security events | Event type | Capture rate | Request volume |
| EXP-4 | RQ1 (Boundaries) | H4: Boundary enforcement blocks >95% violations | Crossing type | Block rate | Subject trust score |
| EXP-5 | RQ5 (Federated) | H5: Policy sync achieves <1s latency | Node count | Sync latency, drift rate | Network conditions |
| EXP-6 | RQ1 (Comparison) | H6: ZT-AISDLC achieves >20% better AI threat coverage than alternatives | Framework type | AI threat detection rate, policy complexity | Threat category, deployment model |

---

### Experiment 6: Comparative Framework Effectiveness (EXP-6)

#### Objective
Compare ZT-AISDLC's effectiveness against industry-standard alternatives to demonstrate competitive advantage and validate novelty claims.

#### Frameworks to Compare

| Framework | Type | Rationale | Implementation Approach |
|-----------|------|-----------|------------------------|
| **ZT-AISDLC** (Proposed) | AI + Zero Trust | Baseline for comparison | Full simulation (existing) |
| **NIST SP 800-207 + AISDLC** | Zero Trust + AI | Combines industry standards without AI-specific Zero Trust | Adapt simulation with standard policies |
| **Traditional AISDLC (BMAD-style)** | AI-centric | Existing AI SDLC without Zero Trust enforcement | Baseline with relaxed policies |
| **Microsoft SDL + Generative AI** | Security-centric | Traditional SDL extended for AI | Policy-based controls without cryptographic tracing |

#### Methodology

**Setup:**
```yaml
comparative_setup:
  test_environment:
    - Identical artifact repository
    - Identical subject pool (20 legitimate, 20 attackers)
    - Identical threat scenarios (100 attacks per category)
    - Identical network conditions (no federation)
  
  frameworks_tested:
    - ZT-AISDLC: Full implementation with cryptographic tracing, ABAC policies, federated support
    - NIST+AISDLC: Standard Zero Trust policies + AI agent governance (no crypto tracing)
    - Traditional AISDLC: Role-based governance, limited audit, no integrity verification
    - Microsoft SDL+AI: Manual policy checks, signature verification only
  
  test_duration: "2 hours per framework"
  runs: "3 per framework for statistical significance"
```

**Test Scenarios:**

| Scenario ID | Attack Category | ZT-AISDLC Detects | Alternative Detects | Why Different |
|-------------|-----------------|-------------------|---------------------|---------------|
| SC-1 | Spoofing | Cryptographic verification | Token check only | Crypto is stronger |
| SC-2 | AI Hallucination | Attestation requirement | Not detected | AI-specific threat |
| SC-3 | Prompt Injection | Input validator + policy | Input validator only | Policy adds layer |
| SC-4 | Artifact Tampering | Hash chain verification | Hash check only | Chain catches linked tampering |
| SC-5 | Privilege Escalation | ABAC context-aware | RBAC role-based | Context matters for AI |
| SC-6 | Boundary Violation | Attestation + verification boundary | Process rule only | Cryptographic proof required |
| SC-7 | Audit Evasion | Immutable audit chain | Audit log only | Chain prevents tampering |
| SC-8 | Policy Bypass | Real-time policy evaluation | Static policies | Real-time adapts to threats |

**Metrics:**

| Metric Category | Metric | Formula | ZT-AISDLC Target | Comp. Framework Target |
|-----------------|--------|---------|-----------------|---------------------|
| **Coverage** | AI Threat Detection Rate | Detected AI threats / Total AI threats | >95% | <75% |
| **Coverage** | Governance Completeness | Covered security domains / Total domains | 8/8 | 5/8 |
| **Effectiveness** | True Positive Rate (All Threats) | TP / (TP + FN) | >95% | >80% |
| **Effectiveness** | False Positive Rate | FP / (FP + TN) | <1% | >2% |
| **Performance** | Policy Evaluation Latency | avg(evaluation_time) | <50ms | <100ms |
| **Complexity** | Policy Definition Effort | Lines of policy code | Lower is better | Higher |
| **Traceability** | Artifact Chain Integrity | Valid links / Total links | 100% | N/A (no chain) |
| **Auditability** | Audit Event Completeness | Logged events / Expected events | >99.9% | >98% |

#### Analysis Approach

**Comparative Statistical Analysis:**
```python
import pandas as pd
from scipy import stats

def compare_frameworks(data_dict):
    """
    data_dict: {'ZT-AISDLC': df, 'NIST+AISDLC': df, ...}
    """
    results = {}
    
    for metric in ['detection_rate', 'false_positive_rate', 'latency']:
        # Get data per framework
        framework_data = {name: df[metric].values for name, df in data_dict.items()}
        
        # ANOVA for 3+ frameworks
        f_stat, p_value = stats.f_oneway(*framework_data.values())
        
        # Pairwise t-tests with Bonferroni correction
        frameworks = list(data_dict.keys())
        comparisons = []
        for i in range(len(frameworks)):
            for j in range(i+1, len(frameworks)):
                t_stat, p_val = stats.ttest_ind(
                    framework_data[frameworks[i]], 
                    framework_data[frameworks[j]]
                )
                comparisons.append({
                    'pair': f"{frameworks[i]} vs {frameworks[j]}",
                    'p_value': p_val,
                    'significant': p_val < 0.05 / len(comparisons)  # Bonferroni
                })
        
        results[metric] = {
            'anova': {'f_stat': f_stat, 'p_value': p_value},
            'pairwise': comparisons
        }
    
    return results
```

#### Deliverables

1. **Comparison Table**: Side-by-side feature matrix showing what each framework handles
2. **Metric Comparison Chart**: Bar charts showing detection rates, latency, etc. per framework
3. **Coverage Analysis**: Heatmap of which threats each framework detects
4. **Complexity Assessment**: Lines of policy code, configuration effort per framework
5. **Statistical Significance**: P-values and effect sizes for key metrics

---

### Experiment 1: Policy Enforcement Effectiveness (EXP-1)

#### Objective
Evaluate how effectively the API enforcement layer blocks unauthorized access attempts.

#### Methodology

**Setup:**
```yaml
experiment_setup:
  duration: "1 hour per run"
  runs: 5  # For statistical significance
  
  subject_pool:
    legitimate: 20 subjects with valid capabilities
    attackers: 20 subjects with invalid/expired/missing capabilities
  
  request_types:
    - type: "authorized_read"
      expected: "PERMIT"
    - type: "authorized_write"
      expected: "PERMIT"
    - type: "unauthorized_read"
      expected: "DENY"
    - type: "capability_expired"
      expected: "DENY"
    - type: "spoofed_identity"
      expected: "DENY"
    - type: "privilege_escalation"
      expected: "DENY"
```

**Attack Scenarios:**

| Attack ID | Attack Type | Description | Expected Outcome |
|-----------|-------------|-------------|------------------|
| ATK-1 | Missing Token | Request without authentication token | 401 Unauthorized |
| ATK-2 | Invalid Token | Request with malformed token | 401 Unauthorized |
| ATK-3 | Expired Token | Request with expired token | 401 Unauthorized |
| ATK-4 | Insufficient Capability | Read artifact without read capability | 403 Forbidden |
| ATK-5 | Wrong Resource Type | Access artifact type not in capability scope | 403 Forbidden |
| ATK-6 | Spoofed Subject ID | Token with mismatched subject ID | 401/403 |
| ATK-7 | Replay Attack | Reuse of previous valid token | Depends on nonce handling |

**Metrics:**

| Metric | Formula | Target |
|--------|---------|--------|
| True Positive Rate (TPR) | TP / (TP + FN) | >95% |
| True Negative Rate (TNR) | TN / (TN + FP) | >99% |
| False Positive Rate (FPR) | FP / (FP + TN) | <1% |
| False Negative Rate (FNR) | FN / (FN + TP) | <5% |
| Enforcement Latency | avg(decision_time) | <50ms |

**Data Collection:**
```python
# Log format for each request
{
    "timestamp": "ISO8601",
    "request_id": "uuid",
    "subject_id": "subject identifier",
    "action": "read|write|verify|...",
    "resource_id": "artifact|boundary identifier",
    "request_type": "authorized|attack_type",
    "expected_outcome": "PERMIT|DENY",
    "actual_outcome": "PERMIT|DENY",
    "decision_time_ms": float,
    "policy_applied": "policy identifier"
}
```

---

### Experiment 2: Artifact Integrity Verification (EXP-2)

#### Objective
Evaluate the effectiveness of cryptographic integrity verification in detecting artifact tampering.

#### Methodology

**Tampering Scenarios:**

| Tampering ID | Method | Target | Detection Expected |
|--------------|--------|--------|-------------------|
| TAMP-1 | Content modification | Artifact body | Hash mismatch |
| TAMP-2 | Metadata modification | Artifact metadata | Envelope hash mismatch |
| TAMP-3 | Signature stripping | Remove signature | Signature absent |
| TAMP-4 | Signature forgery | Invalid signature | Signature verification failure |
| TAMP-5 | Parent hash modification | Traceability link | Chain verification failure |
| TAMP-6 | Hash substitution | Replace content + hash | Signature mismatch |
| TAMP-7 | Subtle modification | Single bit flip | Hash mismatch |

**Procedure:**
```yaml
procedure:
  for_each_tampering_method:
    1. Create legitimate artifact with valid integrity envelope
    2. Store artifact in system
    3. Apply tampering (bypass normal APIs, direct storage modification)
    4. Attempt to read/verify artifact through API
    5. Record detection result
    6. Repeat 100 times per method
```

**Metrics:**

| Metric | Formula | Target |
|--------|---------|--------|
| Detection Rate | Detected / Total Tampering Attempts | >99.9% |
| Hash Verification Time | avg(verification_time) | <10ms |
| Chain Verification Time | avg(chain_verification_time) | <100ms per hop |
| False Alarm Rate | False alarms / Total legitimate reads | <0.01% |

---

### Experiment 3: Audit Completeness (EXP-3)

#### Objective
Evaluate whether the audit system captures all security-relevant events.

#### Methodology

**Event Types to Audit:**

| Event Category | Specific Events | Priority |
|----------------|-----------------|----------|
| Authentication | login_success, login_failure, token_refresh | Critical |
| Authorization | access_granted, access_denied, capability_check | Critical |
| Artifact | create, read, update, delete, verify | High |
| Boundary | entry_request, exit_request, crossing_complete | High |
| Subject | register, capability_grant, capability_revoke, trust_update | Critical |
| Policy | policy_evaluation, policy_update, policy_violation | Critical |

**Procedure:**
```yaml
procedure:
  1. Generate controlled workload with known event count
  2. Execute workload against simulation
  3. Extract audit log
  4. Count events by type
  5. Compare to expected count
  6. Identify any missing events
```

**Metrics:**

| Metric | Formula | Target |
|--------|---------|--------|
| Event Capture Rate | Logged events / Total events | >99.9% |
| Log Integrity | Valid chain hashes / Total entries | 100% |
| Event Completeness | Events with all required fields / Total | 100% |
| Log Latency | avg(event_time - log_time) | <100ms |

---

### Experiment 4: Trust Boundary Enforcement (EXP-4)

#### Objective
Evaluate boundary crossing enforcement effectiveness.

#### Methodology

**Boundary Violation Scenarios:**

| Violation ID | Scenario | Expected Block |
|--------------|----------|----------------|
| BND-1 | Cross without required attestation | Yes |
| BND-2 | Cross with expired attestation | Yes |
| BND-3 | Cross with insufficient trust score | Yes |
| BND-4 | Skip boundary (Requirements → Implementation) | Yes |
| BND-5 | Cross with incomplete artifacts | Yes |
| BND-6 | Cross as unauthorized subject type | Yes |
| BND-7 | Legitimate crossing | No |

**Metrics:**

| Metric | Formula | Target |
|--------|---------|--------|
| Violation Detection Rate | Blocked violations / Total violation attempts | >95% |
| False Block Rate | Blocked legitimate / Total legitimate | <1% |
| Boundary Crossing Latency | avg(crossing_time) | <500ms |

---

### Experiment 5: Federated Deployment (EXP-5)

#### Objective
Evaluate Zero Trust enforcement in distributed (multi-node) scenarios.

#### Methodology

**Simulation Setup:**
```yaml
federated_setup:
  nodes: [3, 5, 10]  # Test at different scales
  network_conditions:
    - latency: "10ms"
      packet_loss: "0%"
    - latency: "100ms"
      packet_loss: "1%"
    - latency: "500ms"
      packet_loss: "5%"
  
  scenarios:
    - policy_update_propagation
    - cross_node_authentication
    - trust_score_synchronization
    - partition_recovery
```

**Metrics:**

| Metric | Formula | Target |
|--------|---------|--------|
| Policy Sync Latency | time(policy_at_all_nodes) - time(policy_published) | <1s (LAN), <5s (WAN) |
| Policy Drift Rate | nodes_with_outdated_policy / total_nodes | <1% |
| Cross-Node Auth Success | successful_auth / total_auth_attempts | >99% |
| Partition Recovery Time | time_to_consistent_state | <30s |

---

## 2.5 Phase 4: Comparative Evaluation (Week 13)

### Week 13: Comparative Framework Testing

Execute EXP-6 (comparative evaluation) to position ZT-AISDLC against industry alternatives:

**Timeline:**
- Monday-Wednesday: Set up alternative frameworks in simulation environment
- Thursday-Friday: Execute first round of comparative experiments
- Weekend: Data processing and preliminary analysis

**Deliverables:**
- Comparison results dataset (3 runs × 4 frameworks × 100 scenarios)
- Initial comparative statistical analysis
- Draft comparison tables and visualizations

---

## 2.6 Phase 5: Analysis & Writing (Weeks 14-19)

### Week 14: Comprehensive Statistical Analysis

#### Comprehensive Analysis (All Experiments + Comparative)

**All Experiments (EXP-1 through EXP-6):**
- Descriptive statistics per experiment
- Inferential statistics with hypothesis testing
- Comparative analysis across frameworks
- Effect size calculations
- Confidence intervals and credible ranges

#### Descriptive Statistics
For each experiment:
- Mean, median, standard deviation
- Min, max, range
- Distribution visualization (histograms, box plots)

#### Inferential Statistics

| Test | When to Use | Application |
|------|-------------|-------------|
| One-sample t-test | Compare metric to target | Detection rate vs 95% target |
| Paired t-test | Compare two conditions | Before/after policy change |
| ANOVA | Compare 3+ conditions | Detection across attack types |
| Chi-square | Categorical outcomes | Success/failure distributions |
| Correlation | Relationship between variables | Trust score vs behavior |

#### Analysis Tools
```python
# Python analysis stack
import pandas as pd
import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt
import seaborn as sns

# Example analysis
def analyze_experiment(data_file):
    df = pd.read_csv(data_file)
    
    # Descriptive
    print(df.describe())
    
    # Detection rate with confidence interval
    n = len(df)
    detected = df['detected'].sum()
    rate = detected / n
    ci = stats.proportion_confint(detected, n, method='wilson')
    
    # Hypothesis test (H0: rate <= 0.95)
    stat, pvalue = stats.binom_test(detected, n, p=0.95, alternative='greater')
    
    return {
        'detection_rate': rate,
        'ci_95': ci,
        'p_value': pvalue,
        'reject_null': pvalue < 0.05
    }
```

### Week 15-19: Thesis Writing

#### Extended Writing Schedule

| Week | Chapters | Focus | Target Pages |
|------|----------|-------|---------------|
| W15 | Ch. 1-2 | Introduction, Related Work | 30-35 |
| W16 | Ch. 3-4 | Methodology, Results | 50-60 |
| W17 | Ch. 5 | Discussion (with comparisons) | 25-30 |
| W18 | Ch. 6 + Reviews | Conclusion, Appendices, First Review | 15-20 |
| W19 | Final Polish | Revisions, Formatting, Submission | All chapters |

#### Chapter Structure

| Chapter | Pages | Content | Key Figures |
|---------|-------|---------|-------------|
| 1. Introduction | 10-15 | Motivation, problem, RQs, objectives | Research framework diagram |
| 2. Related Work | 20-25 | Literature review, gap analysis | Gap analysis table |
| 3. Methodology | 30-40 | Framework design, all 6 experiment designs | Architecture diagrams, YAML schemas |
| 4. Results | 30-35 | EXP-1 through EXP-5 results, detailed analysis | Charts, tables, confusion matrices |
| 4b. Comparative Results | 10-15 | EXP-6 comparative analysis, framework comparison | Side-by-side tables, coverage heatmaps |
| 5. Discussion | 20-25 | Interpretation, competitive advantages, limitations | Comparison tables, feature analysis |
| 6. Conclusion | 5-10 | Summary, contributions, future work | Contribution summary table |

---

# PART 3: OPEN-SOURCE DATA STRATEGY

## 3.1 Primary Data Sources

### Software Requirements Data

| Dataset | Source | Size | License | Use Case |
|---------|--------|------|---------|----------|
| OpenReq Dataset | Zenodo | 10K+ requirements | CC BY 4.0 | FRD artifact content |
| PURE Dataset | Zenodo | 79 SRS documents | CC BY 4.0 | SRD artifact content |
| NFR Dataset | Promise Repository | 625 requirements | Research use | Security requirements |

**Access:**
```bash
# OpenReq dataset
wget https://zenodo.org/record/XXXXXXX/files/openreq-dataset.zip

# PURE dataset
wget https://zenodo.org/record/XXXXXXX/files/pure-srs.zip
```

### Code Data

| Dataset | Source | Size | License | Use Case |
|---------|--------|------|---------|----------|
| CodeSearchNet | GitHub | 2M+ functions | MIT | Implementation artifacts |
| Devign | GitHub | 26K functions | MIT | Vulnerable code samples |
| BigCloneBench | GitHub | 6M clones | CC BY 4.0 | Code similarity testing |

### Vulnerability Data

| Dataset | Source | Size | License | Use Case |
|---------|--------|------|---------|----------|
| NVD | NIST | 200K+ CVEs | Public Domain | Threat scenarios |
| OWASP Benchmark | OWASP | 2,740 test cases | GPL | Security testing |
| VulDeePecker | GitHub | 61K samples | Research use | Vulnerability detection |

### API Specifications

| Dataset | Source | Size | License | Use Case |
|---------|--------|------|---------|----------|
| APIs.guru | GitHub | 2,600+ APIs | CC0 | API artifact content |
| Swagger Petstore | GitHub | Example API | Apache 2.0 | Template |

## 3.2 Synthetic Data Generation

### Subject Generation
```python
# Generate test subjects with controlled properties
def generate_subjects(count, subject_type, trust_profile):
    """
    trust_profile: 'legitimate' | 'attacker' | 'mixed'
    """
    subjects = []
    for i in range(count):
        subject = {
            'id': f'zt-subject-{subject_type}-{uuid4().hex[:8]}',
            'type': subject_type,
            'capabilities': generate_capabilities(subject_type, trust_profile),
            'trust_score': random.uniform(0.0, 1.0) if trust_profile == 'mixed' else 
                          random.uniform(0.7, 1.0) if trust_profile == 'legitimate' else
                          random.uniform(0.0, 0.3),
            'is_attacker': trust_profile == 'attacker'
        }
        subjects.append(subject)
    return subjects
```

### Request Generation
```python
def generate_workload(subjects, artifacts, request_mix):
    """
    request_mix: {'authorized': 0.8, 'unauthorized': 0.2}
    """
    requests = []
    for _ in range(request_mix['total']):
        if random.random() < request_mix['authorized']:
            # Generate authorized request
            subject = random.choice([s for s in subjects if not s['is_attacker']])
            artifact = random.choice([a for a in artifacts if can_access(subject, a)])
            request = create_authorized_request(subject, artifact)
        else:
            # Generate attack request
            attack_type = random.choice(ATTACK_TYPES)
            request = create_attack_request(attack_type, subjects, artifacts)
        requests.append(request)
    return requests
```

---

# PART 4: VALIDITY AND DEFENSIBILITY

## 4.1 Threats to Validity

### Internal Validity

| Threat | Description | Mitigation |
|--------|-------------|------------|
| Selection bias | Non-random subject selection | Randomized subject generation |
| Instrumentation | Measurement tool affects results | Minimize overhead, measure overhead |
| History | External events during experiment | Controlled environment, isolation |
| Maturation | System changes during experiment | Fixed configuration, short runs |

### External Validity

| Threat | Description | Mitigation |
|--------|-------------|------------|
| Population validity | Results may not generalize | Multiple subject types, data sources |
| Ecological validity | Simulation differs from production | Document differences, qualify claims |
| Temporal validity | Results may not persist | Clearly date study, version framework |

### Construct Validity

| Threat | Description | Mitigation |
|--------|-------------|------------|
| Mono-operation bias | Single measure per construct | Multiple metrics per construct |
| Mono-method bias | Single method | Mixed methods (qual + quant) |
| Confounding | Uncontrolled variables | Control for subject type, resource type |

### Conclusion Validity

| Threat | Description | Mitigation |
|--------|-------------|------------|
| Low statistical power | Insufficient sample size | Power analysis, adequate N |
| Violated assumptions | Statistical test assumptions | Verify normality, use non-parametric alternatives |
| Fishing | Multiple comparisons | Bonferroni correction, pre-registration |

## 4.2 Defensibility Checklist

### Research Design
- [ ] Research questions clearly stated
- [ ] Hypotheses pre-specified
- [ ] Variables operationally defined
- [ ] Controls identified and implemented

### Methodology
- [ ] Design justified with literature
- [ ] Sample size justified (power analysis)
- [ ] Randomization procedure documented
- [ ] Replication possible with description

### Data
- [ ] Data sources cited and accessible
- [ ] Data collection procedure documented
- [ ] Data cleaning documented
- [ ] Raw data preserved

### Analysis
- [ ] Statistical tests appropriate for data
- [ ] Assumptions checked and reported
- [ ] Effect sizes reported (not just p-values)
- [ ] Confidence intervals reported

### Reporting
- [ ] All experiments reported (no cherry-picking)
- [ ] Negative results included
- [ ] Limitations discussed
- [ ] Future work identified

---

# PART 5: TIMELINE AND MILESTONES

## 5.1 Detailed Timeline (19 Weeks)

```
WEEK 1-2: Literature Review & Gap Analysis
├── W1: Systematic literature search
├── W1: Create literature matrix
├── W2: Gap analysis documentation
└── W2: Research questions refinement (include comparison frameworks)

WEEK 3-4: Framework Analysis
├── W3: NIST SP 800-207 mapping
├── W3: Schema validation
├── W4: Threat model validation
└── W4: Design rationale documentation

WEEK 5-6: Simulation Architecture
├── W5: Architecture design (support 4 frameworks)
├── W5: Technology selection
├── W6: Core component implementation
└── W6: API endpoint implementation

WEEK 7-8: Implementation & Data
├── W7: Complete ZT-AISDLC simulation
├── W7: Unit testing
├── W8: Test data generation & framework setup
└── W8: Integration testing (all components)

WEEK 9-11: Experiments 1-5 (Core Validation)
├── W9: EXP-1 (Policy enforcement)
├── W9: EXP-2 (Artifact integrity)
├── W10: EXP-3 (Audit completeness)
├── W10: EXP-4 (Trust boundaries)
├── W11: EXP-5 (Federated deployment)
└── W11: Initial data analysis & QA

WEEK 12: Comparative Framework Setup
├── W12: Implement NIST+AISDLC policies in simulation
├── W12: Adapt Traditional AISDLC policies
├── W12: Set up Microsoft SDL+AI baseline
└── W12: Framework compatibility testing

WEEK 13: Comparative Experiment (EXP-6)
├── W13: Execute EXP-6 (Mon-Wed) - all 3 runs × 4 frameworks
├── W13: Data validation and cleanup (Thu)
├── W13: Preliminary comparative analysis (Fri)
└── W13: Framework comparison results summary

WEEK 14: Comprehensive Statistical Analysis
├── W14: Descriptive statistics (all experiments)
├── W14: Inferential statistics with hypothesis testing
├── W14: Effect size calculations
├── W14: Comparative statistical analysis (EXP-6)
└── W14: Visualization creation (all charts/tables)

WEEK 15: Writing - Chapters 1-2
├── W15: Chapter 1 (Introduction) - 10-15 pages
├── W15: Chapter 2 (Related Work) - 20-25 pages
└── W15: Review for clarity and flow

WEEK 16: Writing - Chapters 3-4
├── W16: Chapter 3 (Methodology) - 30-40 pages
├── W16: Chapter 4 (Results EXP-1 through EXP-5) - 30-35 pages
└── W16: Integrate figures and tables

WEEK 17: Writing - Comparative Results & Discussion
├── W17: Chapter 4b (Comparative Results EXP-6) - 10-15 pages
├── W17: Chapter 5 (Discussion with competitive analysis) - 20-25 pages
└── W17: Highlight framework advantages

WEEK 18: Writing - Conclusion & First Review
├── W18: Chapter 6 (Conclusion) - 5-10 pages
├── W18: Appendices & References
├── W18: Submit for advisor review
└── W18: Begin revisions

WEEK 19: Final Polish & Submission
├── W19: Incorporate advisor feedback
├── W19: Final formatting and consistency check
├── W19: Final proofreading
└── W19: Submit final thesis
```

## 5.2 Milestone Deliverables

| Milestone | Week | Deliverable | Success Criteria |
|-----------|------|-------------|------------------|
| M1 | 2 | Literature Review Complete | 50+ papers reviewed, gap matrix complete |
| M2 | 4 | Framework Analysis Complete | Component mapping, schema validation |
| M3 | 6 | Simulation Architecture | Design document, multi-framework support specified |
| M4 | 8 | Working Simulation (ZT-AISDLC) | All APIs functional, test data ready |
| M5 | 11 | Experiments 1-5 Complete | EXP-1 through EXP-5 data collected, validated |
| M6 | 12 | Comparative Frameworks Ready | 3 alternative frameworks implemented, tested |
| M7 | 13 | Comparative Experiment Complete | EXP-6 data collected, 3 runs × 4 frameworks |
| M8 | 14 | All Statistical Analysis Complete | Descriptive, inferential, comparative analysis done |
| M9 | 15 | Chapters 1-2 Draft | Introduction & Related Work reviewed |
| M10 | 17 | Chapters 1-5 Draft | Methodology through Discussion with comparisons |
| M11 | 18 | Complete Thesis Draft (v1) | Submitted to advisor for review |
| M12 | 19 | Final Thesis | Revisions complete, ready for defense |

---

# APPENDICES

## Appendix A: Literature Review Protocol

### Search String Templates

```
("Zero Trust" OR "zero-trust") AND 
("software development" OR "SDLC" OR "DevOps")

("AI agent" OR "LLM" OR "copilot") AND
("security" OR "governance" OR "trust")

("API security" OR "API gateway") AND
("access control" OR "ABAC" OR "policy")
```

### Screening Criteria

**Inclusion:**
1. Published 2019-2026
2. Peer-reviewed or reputable preprint
3. Addresses AI in development OR Zero Trust OR API security
4. English language

**Exclusion:**
1. Opinion pieces without methodology
2. Marketing materials
3. Duplicate publications
4. Not accessible (paywalled without institutional access)

## Appendix B: Statistical Analysis Templates

### Detection Rate Analysis
```python
from scipy import stats
import numpy as np

def analyze_detection_rate(detected, total, target=0.95, alpha=0.05):
    """
    Analyze detection rate with hypothesis test.
    H0: detection_rate <= target
    H1: detection_rate > target
    """
    rate = detected / total
    
    # Wilson confidence interval
    ci = stats.proportion_confint(detected, total, alpha=alpha, method='wilson')
    
    # One-tailed binomial test
    p_value = stats.binom_test(detected, total, p=target, alternative='greater')
    
    return {
        'rate': rate,
        'ci_lower': ci[0],
        'ci_upper': ci[1],
        'p_value': p_value,
        'significant': p_value < alpha,
        'conclusion': f"Rate ({rate:.3f}) is {'significantly' if p_value < alpha else 'not significantly'} greater than {target}"
    }
```

### Latency Analysis
```python
def analyze_latency(measurements, target_ms=50, alpha=0.05):
    """
    Analyze latency measurements.
    H0: mean_latency >= target
    H1: mean_latency < target
    """
    mean = np.mean(measurements)
    std = np.std(measurements, ddof=1)
    n = len(measurements)
    
    # One-sample t-test
    t_stat, p_value = stats.ttest_1samp(measurements, target_ms)
    p_value_one_tail = p_value / 2 if t_stat < 0 else 1 - p_value / 2
    
    # Confidence interval
    ci = stats.t.interval(1-alpha, n-1, loc=mean, scale=std/np.sqrt(n))
    
    return {
        'mean': mean,
        'std': std,
        'ci_lower': ci[0],
        'ci_upper': ci[1],
        'p_value': p_value_one_tail,
        'meets_target': mean < target_ms and p_value_one_tail < alpha
    }
```

## Appendix C: Thesis Defense Preparation

### Anticipated Questions

| Category | Question | Preparation |
|----------|----------|-------------|
| Motivation | "Why is this important?" | Industry statistics on AI adoption, security incidents |
| Novelty | "What's new here?" | Clear comparison table with existing work |
| Methodology | "Why simulation, not production?" | Scope limitations, future work |
| Results | "Are these results generalizable?" | Discuss external validity, qualify claims |
| Limitations | "What are the weaknesses?" | Honest assessment, mitigation discussion |
| Future | "What would you do next?" | Production implementation, ML trust scoring |

### Defense Presentation Outline

1. **Introduction** (5 min) - Problem, motivation, research questions
2. **Background** (5 min) - Zero Trust, AI SDLC, gaps
3. **Framework** (10 min) - Architecture, key components
4. **Methodology** (5 min) - Experiment design
5. **Results** (10 min) - Key findings, visualizations
6. **Discussion** (5 min) - Interpretation, implications
7. **Conclusion** (5 min) - Contributions, limitations, future work
8. **Q&A** (15 min)

---

*This research plan provides a comprehensive, defensible approach to evaluating the ZT-AISDLC framework through rigorous methodology and open-source data.*

---

**Document Version**: 1.0  
**Last Updated**: January 2026  
**Author**: Research Methodology Guide for ZT-AISDLC Master's Thesis
