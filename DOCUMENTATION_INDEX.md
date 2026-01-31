# ZT-AISDLC Documentation Overview

**Framework**: Zero Trust–Oriented AI Software Development Life Cycle  
**Version**: 2.0.0-research  
**Master's Thesis**: Integrating Zero-Trust Principles into the AI Software Development Life Cycle for Federated Edge AI Systems

---

## 📖 Documentation Guide

### Quick Start

| If you want to... | Read this document |
|-------------------|-------------------|
| **Get thesis defense overview** | [THESIS_SUMMARY.md](THESIS_SUMMARY.md) - Executive summary for thesis defense |
| **Understand the framework** | [README.md](README.md) - Technical architecture & concepts |
| **Use the framework** | [GUIDE.md](GUIDE.md) - Step-by-step usage guide |
| **Run experiments** | [experiment_main/EXPERIMENT_DOCUMENTATION.md](experiment_main/EXPERIMENT_DOCUMENTATION.md) - Full experiment guide |
| **Prepare thesis data** | [THESIS_DATA_GUIDE.md](THESIS_DATA_GUIDE.md) - Data preparation quick start |
| **Review audit status** | [AUDIT_REPORT.md](AUDIT_REPORT.md) - Framework integration audit |
| **Conduct thesis research** | [VIRTUAL_LAB_RESEARCH_PLAN.md](VIRTUAL_LAB_RESEARCH_PLAN.md) - Complete 18-week research plan |
| **Set up the virtual lab** | [QUICKSTART_VIRTUAL_LAB.md](QUICKSTART_VIRTUAL_LAB.md) - Implementation guide for RTX 4000 Ada GPU |
| **Initialize the framework** | [ZT-AISDLC_INIT.md](ZT-AISDLC_INIT.md) - Technical initialization protocol |

---

## 📂 Core Documentation Files

### [README.md](README.md)
**Purpose**: Main framework documentation  
**Audience**: Developers, researchers, security architects  
**Contents**:
- Framework overview & architecture
- Zero Trust principles application
- Core components (subjects, boundaries, artifacts, APIs)
- Threat model overview
- Federated/edge AI considerations

### [GUIDE.md](GUIDE.md)
**Purpose**: Beginner-friendly usage guide  
**Audience**: New users, students  
**Contents**:
- Step-by-step framework exploration
- How to read YAML schemas
- Example workflows
- Research applications
- Integration examples
- FAQs

### [VIRTUAL_LAB_RESEARCH_PLAN.md](VIRTUAL_LAB_RESEARCH_PLAN.md)
**Purpose**: Complete thesis research methodology  
**Audience**: Thesis committee, researchers  
**Contents**:
- 18-week research timeline
- Virtual laboratory architecture (6-node federated edge simulation)
- All 6 experiments (EXP-1 through EXP-6)
- Statistical analysis plan
- Defense preparation & anticipated questions
- Comparative evaluation framework

**Key Details**:
- Hardware: Nvidia RTX 4000 Ada Generation (20GB VRAM)
- AI Models: Llama 3 8B, CodeLlama 7B, DeepSeek Coder 6.7B, StarCoder 1B, TinyLlama 1.1B
- Deployment: Docker Compose + Kubernetes (kind)
- No IRB required (automated agents, no human participants)

### [QUICKSTART_VIRTUAL_LAB.md](QUICKSTART_VIRTUAL_LAB.md)
**Purpose**: Practical setup instructions  
**Audience**: Implementation engineers  
**Contents**:
- Prerequisites installation (Docker, CUDA, Ollama)
- AI model download instructions
- Docker Compose configuration
- Step-by-step environment setup
- Troubleshooting guide
- Resource usage estimates

### [ZT-AISDLC_INIT.md](ZT-AISDLC_INIT.md)
**Purpose**: Framework initialization protocol  
**Audience**: System administrators  
**Contents**:
- Security context establishment
- Policy Authority bootstrap
- PDP/PEP initialization
- Audit system configuration
- Subject provisioning procedures

---

## 📁 Component Documentation

### Subjects (`subjects/README.md`)
Defines AI agents as Zero Trust subjects with cryptographic identity, explicit capabilities, and dynamic trust scoring.

**Key Files**:
- `subject-schema.yaml` - YAML schema for subject definitions
- `analyst-subject.yaml` - Requirements analyst agent
- `architect-subject.yaml` - System architect agent
- `developer-subject.yaml` - Code developer agent
- `verifier-subject.yaml` - Independent verification agent
- `policy-authority-subject.yaml` - Policy management agent

### Trust Boundaries (`trust-boundaries/README.md`)
Models SDLC phases as security perimeters with entry/exit policies.

**Key Files**:
- `boundary-schema.yaml` - YAML schema for boundary definitions
- `requirements-boundary.yaml` - Requirements phase boundary
- `design-boundary.yaml` - Design phase boundary
- `implementation-boundary.yaml` - Implementation phase boundary
- `verification-boundary.yaml` - Verification phase boundary
- `deployment-boundary.yaml` - Deployment phase boundary

### Artifacts (`artifacts/README.md`)
Defines security-critical documents with cryptographic integrity and traceability chains.

**Key Files**:
- `artifact-schema.yaml` - YAML schema for artifact definitions
- `frd/FRD_Template.md` - Functional Requirements Document template
- `srd/SRD_Template.md` - System Requirements Document template
- `verification/Verification_Report_Template.md` - Verification report template

### API Specifications (`api-specifications/README.md`)
Defines API-level enforcement as the primary Zero Trust security surface.

**Key Files**:
- `api-security-schema.yaml` - Comprehensive API security specifications

### Threat Model (`threat-model/README.md`)
Extends STRIDE methodology with AI-specific threats (hallucination, prompt injection, model poisoning).

**Key Files**:
- `threat-taxonomy.yaml` - Complete threat categorization
- `mitigation-catalog.yaml` - Threat-to-control mappings

### Policies (`policies/README.md`)
Default-deny policy framework for ABAC enforcement.

---

## 🎓 For Thesis Researchers

### Research Workflow

```
1. Read VIRTUAL_LAB_RESEARCH_PLAN.md (understand methodology)
   ↓
2. Read QUICKSTART_VIRTUAL_LAB.md (setup environment)
   ↓
3. Follow Week 1-4: Setup & Implementation
   ↓
4. Follow Week 5-8: Framework Implementation
   ↓
5. Follow Week 9-13: Run Experiments (EXP-1 to EXP-6)
   ↓
6. Follow Week 14-16: Statistical Analysis
   ↓
7. Follow Week 17-18: Thesis Writing & Defense Prep
```

### Key Research Questions

| RQ | Question | Evaluation Method |
|----|----------|-------------------|
| RQ1 | How can Zero Trust principles be systematically applied to AI-assisted SDLC? | Framework analysis, comparative evaluation (EXP-6) |
| RQ2 | What is the performance overhead of API-level Zero Trust enforcement? | Performance benchmarking (EXP-1) |
| RQ3 | How effective is cryptographic traceability for artifact integrity? | Federated integrity experiments (EXP-2) |
| RQ4 | Can Zero Trust audit mechanisms provide complete observability? | Audit completeness testing (EXP-3) |
| RQ5 | How effective is trust boundary enforcement in federated edge scenarios? | Boundary enforcement evaluation (EXP-4, EXP-5) |

### Experiments Overview

| Experiment | Duration | Metrics |
|------------|----------|---------|
| EXP-1: Performance Overhead | 2 days | Latency, throughput, resource utilization |
| EXP-2: Federated Integrity | 4 days | Hash verification success rate, tamper detection |
| EXP-3: Audit Completeness | 5 days | Coverage %, log integrity, forensic capability |
| EXP-4: Boundary Enforcement | 2 days | Unauthorized crossing prevention rate |
| EXP-5: Edge Threat Resilience | 3 days | Attack detection rate, mitigation effectiveness |
| EXP-6: Comparative Evaluation | 4 days | ZT-AISDLC vs. NIST+AISDLC, Traditional AISDLC, Microsoft SDL+AI |

---

## 🔧 For Framework Users

### Implementation Workflow

```
1. Read README.md (understand architecture)
   ↓
2. Read GUIDE.md (learn usage patterns)
   ↓
3. Read ZT-AISDLC_INIT.md (understand initialization)
   ↓
4. Explore subjects/ (understand agent model)
   ↓
5. Explore trust-boundaries/ (understand SDLC phases)
   ↓
6. Explore artifacts/ (understand document templates)
   ↓
7. Implement API gateway (api-specifications/)
   ↓
8. Deploy & test
```

---

## 📊 Quick Reference

### Framework Statistics

- **Subjects**: 5 defined (Analyst, Architect, Developer, Verifier, Policy Authority)
- **Trust Boundaries**: 5 SDLC phases (Requirements → Design → Implementation → Verification → Deployment)
- **Artifacts**: 3 templates (FRD, SRD, Verification Report)
- **Threats**: 20+ categorized (STRIDE + AI-specific)
- **API Security Controls**: Authentication, Authorization (ABAC), Integrity, Audit
- **Zero Trust Principles**: All 5 NIST SP 800-207 principles applied

### Technology Stack (Virtual Lab)

| Component | Technology |
|-----------|-----------|
| Containerization | Docker Compose, Kubernetes (kind) |
| AI Models | Llama 3 8B, CodeLlama 7B, DeepSeek Coder 6.7B, StarCoder 1B, TinyLlama 1.1B |
| Model Runtime | Ollama (easier) or vLLM (performance) |
| Policy Engine | Open Policy Agent (OPA) |
| Database | PostgreSQL 15 |
| Audit Logging | Elasticsearch 8.11 |
| Monitoring | Prometheus + Grafana |
| API Gateway | FastAPI (Python) |
| Cryptography | PyNaCl (Ed25519 signatures, SHA-256 hashing) |

---

## 🔗 External References

- **Zero Trust**: NIST SP 800-207 - Zero Trust Architecture
- **AI Security**: OWASP Top 10 for LLM Applications
- **Threat Modeling**: MITRE ATLAS (Adversarial Threat Landscape for AI Systems)
- **SDLC Security**: NIST SSDF (Secure Software Development Framework)

---

**Last Updated**: January 19, 2026  
**Framework Version**: 2.0.0-research  
**Thesis Defense Date**: TBD (approximately June 2026, after 18-week research timeline)
