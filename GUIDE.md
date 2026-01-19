# ZT-AISDLC Usage Guide

## Master's Thesis: Integrating Zero-Trust Principles into the AI Software Development Life Cycle for Federated Edge AI Systems

> **Document Purpose**: Beginner-friendly guide for understanding and using the ZT-AISDLC framework.
>
> **For Thesis Research**: See [VIRTUAL_LAB_RESEARCH_PLAN.md](VIRTUAL_LAB_RESEARCH_PLAN.md) for complete research methodology.

---

# PART 1: FRAMEWORK OVERVIEW

## 2.1 Prerequisites

### Required Knowledge
- Basic understanding of Zero Trust security principles
- Familiarity with YAML/Markdown file formats
- Understanding of SDLC phases
- Basic knowledge of API security concepts

### Environment Setup
```bash
# Clone the repository
git clone <repository-url>
cd ZT-AISDLC

# No build dependencies - this is a specification framework
# All files are YAML/Markdown documentation
```

## 2.2 Framework Overview

### What is ZT-AISDLC?

ZT-AISDLC applies Zero Trust security principles to AI-assisted software development:

**Traditional AI SDLC:**
```mermaid
flowchart LR
    Agent["🤖 AI Agent"] -->|executes| Workflow["📋 Workflow"] -->|produces| Document["📄 Document"]
```

**ZT-AISDLC (Zero Trust):**
```mermaid
flowchart LR
    Subject["👤 <b>Subject</b><br/><i>🔑 Identity</i>"]
    API["🔒 <b>API</b><br/><i>📋 Policy Eval</i>"]
    Boundary["🚧 <b>Boundary</b><br/><i>✅ Trust Check</i>"]
    Artifact["📄 <b>Artifact</b><br/><i>🔗 Integrity</i>"]
    
    Subject -->|authenticated| API -->|authorized| Boundary -->|verified| Artifact
```

### Core Principle: "Never Trust, Always Verify"

Every action in the framework requires:
1. **Identity Verification** - Who is making the request?
2. **Policy Evaluation** - Is this action authorized?
3. **Integrity Protection** - Is the output tamper-proof?
4. **Audit Logging** - Is this action recorded?

## 2.3 Step-by-Step Framework Exploration

### Step 1: Understand the Architecture

Read [README.md](README.md) to understand:
- The five Zero Trust principles applied
- The conceptual architecture diagram
- How SDLC phases map to trust boundaries
- The API enforcement model

### Step 2: Explore Subjects

Navigate to `subjects/` and examine:

1. **[README.md](subjects/README.md)** - Explains how AI agents become Zero Trust subjects
2. **[subject-schema.yaml](subjects/subject-schema.yaml)** - The formal schema for subject definitions
3. **Individual subjects** (e.g., `analyst-subject.yaml`) - See how capabilities are explicitly defined

**Key Observation**: Each subject has:
- `identity` - Cryptographic credentials
- `capabilities` - Explicit permissions (not implicit)
- `security_constraints` - What they cannot do
- `trust_attributes` - Dynamic trust scoring

### Step 3: Explore Trust Boundaries

Navigate to `trust-boundaries/` and examine:

1. **[README.md](trust-boundaries/README.md)** - Explains trust boundaries vs workflows
2. **[boundary-schema.yaml](trust-boundaries/boundary-schema.yaml)** - Boundary definition schema
3. **Individual boundaries** (e.g., `requirements-boundary.yaml`) - Entry/exit policies

**Key Observation**: Each boundary has:
- `entry_policy` - Prerequisites to enter (attestations, approvals)
- `exit_policy` - Requirements to leave (verifications, completeness)
- `enforcement_points` - Where policy is checked

### Step 4: Explore Artifacts

Navigate to `artifacts/` and examine:

1. **[README.md](artifacts/README.md)** - Explains the security envelope model
2. **[artifact-schema.yaml](artifacts/artifact-schema.yaml)** - Security envelope schema
3. **Templates** (e.g., `frd/FRD_Template.md`) - Security-enhanced document templates

**Key Observation**: Each artifact has:
- `security_envelope.integrity` - Hash and signature
- `security_envelope.traceability` - Link to parent artifacts
- `security_envelope.access_policy` - Who can read/modify

### Step 5: Explore API Enforcement

Navigate to `api-specifications/` and examine:

1. **[README.md](api-specifications/README.md)** - API as the enforcement surface
2. **[api-security-schema.yaml](api-specifications/api-security-schema.yaml)** - API security specifications

**Key Observation**: APIs enforce:
- Authentication (bearer tokens, mTLS)
- Authorization (ABAC policy evaluation)
- Input validation
- Rate limiting
- Comprehensive audit logging

### Step 6: Explore Threat Model

Navigate to `threat-model/` and examine:

1. **[threat-taxonomy.yaml](threat-model/threat-taxonomy.yaml)** - STRIDE + AI-specific threats
2. **[mitigation-catalog.yaml](threat-model/mitigation-catalog.yaml)** - Threat-control mappings

**Key Observation**: AI-specific threats include:
- Hallucination - AI generating false information
- Prompt injection - Malicious input manipulation
- Model manipulation - Tampering with AI models

## 2.4 How Zero Trust is Enforced

### Per-Request Flow

```yaml
request_flow:
  1_subject_authenticates:
    - Subject presents identity token
    - API Gateway verifies token signature
    - Subject identity extracted
    
  2_policy_evaluation:
    - PDP receives: (subject, action, resource, context)
    - ABAC policies evaluated
    - Trust score checked
    - Decision: PERMIT or DENY
    
  3_action_execution:
    - If PERMIT: action proceeds
    - Artifact created with security envelope
    - Hash computed, signature applied
    
  4_audit_logging:
    - All details logged
    - Hash-chained for integrity
    - Non-repudiable record
```

### Boundary Crossing Flow

```yaml
boundary_crossing:
  1_exit_current_boundary:
    - All exit conditions verified
    - All required artifacts complete
    - Attestation obtained if required
    
  2_crossing_authorization:
    - Boundary transition policy evaluated
    - Subjects authorized for next boundary
    
  3_enter_next_boundary:
    - Entry prerequisites verified
    - Subjects provisioned with new capabilities
    - Audit record created
```

## 2.5 Sample Workflow: Requirements to Design

```yaml
scenario: "Moving from Requirements Boundary to Design Boundary"

phase_1_requirements:
  subject: "Analyst Subject"
  boundary: "Requirements Boundary"
  actions:
    - "Create FRD artifact"
    - "Identify security requirements"
    - "Identify threats"
  outputs:
    - artifact: "FRD-001"
      hash: "sha256:abc..."
      signed_by: "analyst_001"

boundary_crossing:
  attestation_required: true
  verifier: "Verifier Subject (independent)"
  verification:
    - "FRD completeness verified"
    - "Security requirements present"
    - "Threats identified"
  attestation:
    artifact_id: "ATTEST-001"
    statement: "FRD-001 meets exit criteria"
    signed_by: "verifier_001"

phase_2_design:
  subject: "Architect Subject"
  boundary: "Design Boundary"
  entry_verification:
    - "FRD-001 hash verified"
    - "ATTEST-001 signature verified"
  actions:
    - "Create SRD artifact"
    - "Define trust boundaries"
    - "Design security controls"
  traceability:
    - "SRD-001 traces to FRD-001"
```

---

# PART 2: ADVANCED USAGE & RESEARCH

## 2.1 Research Applications

This framework is designed to enable academic research on Zero Trust principles in AI-assisted SDLC. For complete thesis research methodology, see:

- **[VIRTUAL_LAB_RESEARCH_PLAN.md](VIRTUAL_LAB_RESEARCH_PLAN.md)** - Complete 18-week virtual laboratory research plan
- **[QUICKSTART_VIRTUAL_LAB.md](QUICKSTART_VIRTUAL_LAB.md)** - Implementation setup guide

### Key Research-Enabling Features

| Feature | Location | Research Capability |
|---------|----------|---------------------|
| **Trust Boundaries** | `trust-boundaries/` | Measure boundary enforcement effectiveness |
| **Policy APIs** | `api-specifications/` | Measure policy evaluation latency, denial rates |
| **Traceable Artifacts** | `artifacts/` | Measure integrity verification success rates |
| **Threat Model** | `threat-model/` | Evaluate coverage of AI-specific threats |
| **Federated Support** | Throughout | Simulate distributed edge deployments |

### Framework Contributions

| Contribution | Novelty |
|--------------|---------|
| **Zero Trust for AI SDLC** | First systematic application of NIST SP 800-207 to AI-assisted development |
| **API-Centric Enforcement** | APIs as primary Zero Trust enforcement surface (vs. network-centric) |
| **Cryptographic Traceability** | Hash chains as active security control (not just compliance audit) |
| **AI Threat Taxonomy** | STRIDE extension with hallucination, prompt injection, model poisoning |
| **Federated Edge Model** | Distributed trust enforcement for edge AI deployments |

---

## 2.2 Extension Points

### Adding New Subjects

1. Create YAML file in `subjects/` following `subject-schema.yaml`
2. Define identity, capabilities, constraints, and trust attributes
3. Update API policies to recognize new subject type

### Adding New Trust Boundaries

1. Create YAML file in `trust-boundaries/` following `boundary-schema.yaml`
2. Define entry/exit policies
3. Specify enforcement points and verification requirements

### Adding New Threats

1. Update `threat-model/threat-taxonomy.yaml`
2. Map threat to STRIDE category or create new AI-specific category
3. Define mitigation controls in `threat-model/mitigation-catalog.yaml`

---

## 2.3 Integration with Tools

### Integration with CI/CD Pipelines

The framework can be integrated with existing DevSecOps tools:

```yaml
# Example: GitHub Actions integration
name: ZT-AISDLC Enforcement
on: [pull_request]
jobs:
  verify-zt-compliance:
    runs-on: ubuntu-latest
    steps:
      - name: Verify subject identity
        run: verify_subject_token.sh
      - name: Check boundary policy
        run: evaluate_boundary_policy.sh
      - name: Verify artifact integrity
        run: verify_artifact_hash.sh
```

### Integration with AI Coding Assistants

```python
# Example: GitHub Copilot with ZT enforcement
from zt_aisdlc import SubjectAuthenticator, PolicyEvaluator

authenticator = SubjectAuthenticator()
policy_eval = PolicyEvaluator()

# Authenticate AI agent
subject_token = authenticator.authenticate("developer_001")

# Evaluate action against policy
action = {
    "subject": "developer_001",
    "action": "generate_code",
    "resource": "src/api/auth.py",
    "context": {"phase": "implementation"}
}

decision = policy_eval.evaluate(subject_token, action)
if decision == "PERMIT":
    # Allow code generation
    pass
else:
    # Block and log denial
    pass
```

---

## 2.4 Frequently Asked Questions

### Q: Is this framework production-ready?

**A**: This is an **academic research prototype**. It's designed for thesis research and threat modeling, not production deployment. For production use, you would need to implement the API gateway, PDP, and artifact storage with enterprise-grade security.

### Q: How does this differ from traditional SDLC security?

**A**: Traditional SDLC security adds security activities (threat modeling, code review) to existing workflows. ZT-AISDLC redesigns the architecture with **trust boundaries**, **cryptographic identity**, and **continuous verification** at the API level.

### Q: Can this work with existing AI coding tools?

**A**: Yes, in principle. Tools like GitHub Copilot, Amazon CodeWhisperer, or ChatGPT would need to authenticate as subjects and interact through the API gateway. This would require wrapper integration.

### Q: What's the performance overhead?

**A**: The virtual laboratory research plan includes performance benchmarking (EXP-1). Expected overhead:
- Authentication: ~10-50ms per API call
- Policy evaluation: ~50-200ms per action
- Hash verification: ~1-5ms per artifact
- Total: ~60-260ms per operation

### Q: Does this require blockchain?

**A**: No. The framework uses hash chains (Merkle trees) for artifact integrity, which don't require blockchain infrastructure. All operations are local or within trusted infrastructure.

---

## 2.5 Further Reading

### Zero Trust Architecture
- NIST SP 800-207: Zero Trust Architecture
- Google BeyondCorp research papers
- CISA Zero Trust Maturity Model

### AI Security
- OWASP Top 10 for LLM Applications
- MITRE ATLAS (Adversarial Threat Landscape for AI Systems)
- Microsoft AI Security Framework

### Software Development Security
- NIST SSDF (Secure Software Development Framework)
- Microsoft Security Development Lifecycle (SDL)
- OWASP Software Assurance Maturity Model (SAMM)

### Academic Research
- See [VIRTUAL_LAB_RESEARCH_PLAN.md](VIRTUAL_LAB_RESEARCH_PLAN.md) Section 2.5 for complete literature review

---

**For complete thesis research methodology, experimental protocols, and defense preparation, see [VIRTUAL_LAB_RESEARCH_PLAN.md](VIRTUAL_LAB_RESEARCH_PLAN.md).**
