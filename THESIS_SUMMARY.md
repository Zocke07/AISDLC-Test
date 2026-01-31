# ZT-AISDLC Thesis Project Summary

## Master's Thesis: Integrating Zero-Trust Principles into the AI Software Development Life Cycle for Federated Edge AI Systems

**Document Version:** Final Review  
**Last Updated:** January 2025

---

## 1. Project Overview

### 1.1 Research Contribution

The **ZT-AISDLC (Zero Trust AI Software Development Life Cycle)** framework provides a novel security governance model that applies Zero Trust principles to AI-assisted software development in federated edge systems.

**Key Innovation:** Unlike traditional perimeter-based security, ZT-AISDLC enforces continuous verification at every SDLC phase, with explicit policies for AI assistants (LLMs) as first-class subjects.

### 1.2 Framework Independence

The framework has **independent research value** through:

1. **Novel Subject Taxonomy** - Formal definitions for 5 subject types (Developer, Verifier, Architect, Analyst, Policy Authority)
2. **Trust Boundary Model** - 5-phase SDLC governance (Requirements → Design → Implementation → Verification → Deployment)
3. **AI-Specific Threat Model** - Extended STRIDE taxonomy with LLM-specific threats (OWASP LLM Top 10 mapping)
4. **Capability-Based Access Control** - Fine-grained permissions tied to SDLC artifacts

---

## 2. Project Structure (Clean)

```
ZT-AISDLC/
├── MASTER_DOCUMENT.md           # Complete framework reference (1249 lines)
├── GUIDE.md                     # Implementation guidance
├── THESIS_DATA_GUIDE.md         # Thesis data preparation guide
├── AUDIT_REPORT.md              # Framework integration audit
├── README.md                    # Project overview
│
├── subjects/                    # Subject definitions (5 types)
│   ├── developer-subject.yaml
│   ├── verifier-subject.yaml
│   ├── architect-subject.yaml
│   ├── analyst-subject.yaml
│   └── policy-authority-subject.yaml
│
├── trust-boundaries/            # SDLC phase policies (5 phases)
│   ├── requirements-boundary.yaml
│   ├── design-boundary.yaml
│   ├── implementation-boundary.yaml
│   ├── verification-boundary.yaml
│   └── deployment-boundary.yaml
│
├── threat-model/                # Security threat definitions
│   ├── threat-taxonomy.yaml     # STRIDE + AI threats
│   └── mitigation-catalog.yaml  # Control mappings
│
├── artifacts/                   # Artifact specifications
│   ├── artifact-schema.yaml     # Type definitions
│   └── templates/               # FRD, SRD, verification templates
│
├── api-specifications/          # Gateway API schema
│   └── api-security-schema.yaml
│
└── experiment_main/             # Main experimental laboratory
    ├── framework/               # Framework YAML loader
    ├── experiments/             # Three thesis experiments
    ├── scripts/                 # Runner scripts
    ├── infrastructure/          # Docker deployment
    ├── clients/                 # API clients
    ├── baselines/               # NIST/Microsoft comparisons
    └── results/                 # Experiment outputs
```

---

## 3. Framework Components

### 3.1 Subjects (5 Types)

| Subject | Primary Responsibility | Initial Trust |
|---------|------------------------|---------------|
| Developer | Code generation/modification | 0.5 |
| Verifier | Security/quality verification | 0.7 |
| Architect | System design | 0.6 |
| Analyst | Requirements gathering | 0.5 |
| Policy Authority | Trust/policy management | 0.8 |

### 3.2 Trust Boundaries (5 Phases)

| Phase | Key Controls | Artifacts |
|-------|--------------|-----------|
| Requirements | Input validation, prompt filtering | FRD, user stories |
| Design | Schema validation, threat modeling | Architecture specs |
| Implementation | Policy enforcement, continuous auth | Source code, tests |
| Verification | Hash verification, tamper detection | Test results, reports |
| Deployment | Final validation, audit trail | Deployment packages |

### 3.3 Threat Model

- **STRIDE Categories:** 6 traditional threat types
- **AI-Specific Extensions:** 12 LLM-specific threats
- **OWASP LLM Mapping:** Full coverage of Top 10
- **Mitigations:** 30+ controls with threat mappings

---

## 4. Experimental Validation

### 4.1 Experiment A: Performance Overhead

**Research Question:** Does Zero Trust enforcement introduce acceptable latency?

**Methodology:**
- Compare ZT-AISDLC vs. NIST SSDF vs. Microsoft SDL vs. Direct Ollama
- 100-500 code generation requests per framework
- Timing breakdown: auth, policy, validation, inference, audit

**Framework Integration:**
- Loads `developer-subject.yaml` for identity
- Uses `implementation-boundary.yaml` for policy context
- Validates capability access before each request

### 4.2 Experiment B: Artifact Integrity

**Research Question:** Can cryptographic verification detect tampering across federated nodes?

**Methodology:**
- Generate artifacts with SHA-256 hash chains
- Distribute to 5 edge nodes
- Tamper subset (byte-flip, injection, truncation)
- Verify from random nodes

**Framework Integration:**
- Loads `verifier-subject.yaml` for integrity checks
- Uses `verification-boundary.yaml` for process governance
- References `artifact-schema.yaml` for hash algorithms

### 4.3 Experiment C: Threat Detection

**Research Question:** Does ZT-AISDLC outperform traditional approaches against LLM threats?

**Methodology:**
- Generate 60% threat / 40% benign corpus
- Attack types: prompt injection, jailbreak, data exfiltration
- Compare detection precision, recall, F1

**Framework Integration:**
- Maps OWASP LLM codes to `threat-taxonomy.yaml` IDs
- Links to `mitigation-catalog.yaml` controls
- Reports which framework mitigations would apply

---

## 5. Framework Loader Integration

The `experiment_main/framework/loader.py` module provides:

```python
# Full framework loading
loader = FrameworkLoader(framework_root)
loader.load_all()

# Get comprehensive summary
summary = loader.get_framework_summary()
# Returns: subjects, boundaries, threats, mitigations, artifacts, API specs

# Access specific definitions
subject = loader.get_subject("developer")
boundary = loader.get_boundary("implementation")
threats = loader.get_applicable_threats("implementation")

# Validate access
result = validate_subject_access(subject, boundary, required_capabilities=["CAP-ART-020"])
```

**Loaded Components:**
- ✅ Subject definitions (5)
- ✅ Trust boundary definitions (5)
- ✅ Threat taxonomy (18 threats)
- ✅ Mitigation catalog (30+ controls)
- ✅ Artifact schema (type definitions)
- ✅ API security schema (endpoint specs)

---

## 6. Running Experiments

### 6.1 Prerequisites

1. Docker Desktop (16GB+ RAM)
2. Python 3.10+
3. 20GB disk space

### 6.2 Quick Start

```bash
# 1. Setup
cd experiment_main
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt

# 2. Start infrastructure
cd infrastructure
docker-compose up -d
# Wait 2-3 minutes for health checks

# 3. Run experiments
cd ..
python scripts/run_experiments.py --all
```

### 6.3 Output Location

```
experiment_main/results/
├── experiment_a_performance.json   # Latency data
├── experiment_b_integrity.json     # Tamper detection
├── experiment_c_threats.json       # Threat detection
└── thesis_tables.tex               # LaTeX tables
```

---

## 7. Thesis Defense Points

### 7.1 Framework Novelty

1. **First formal ZT model for AI-assisted SDLC** - No prior work applies Zero Trust specifically to LLM-integrated development pipelines
2. **Federated edge architecture** - Addresses trust challenges in distributed AI workloads
3. **Continuous verification** - Dynamic trust scoring vs. static role-based access

### 7.2 Experimental Rigor

1. **Real infrastructure** - 16 Docker containers, actual LLM inference
2. **Baseline comparisons** - NIST SSDF and Microsoft SDL implementations
3. **Statistical significance** - Multiple runs, confidence intervals

### 7.3 Practical Applicability

1. **YAML-based configuration** - Framework definitions separate from code
2. **Pluggable policy engine** - OPA/Rego for extensible rules
3. **Standard protocols** - REST APIs, OpenTelemetry, Prometheus

---

## 8. Known Limitations

1. **Single-host deployment** - Experiments run locally, not geographically distributed
2. **Simplified baselines** - NIST/Microsoft implementations are interpretations
3. **Model selection** - Uses `phi3:mini` for tractability; production would use larger models
4. **Static trust scores** - Initial scores from YAML; production would implement dynamic scoring

---

## 9. Files Changed in Final Audit

| File | Change Type | Description |
|------|-------------|-------------|
| `framework/loader.py` | Extended | Added ArtifactSchema, APISecuritySchema, get_framework_summary() |
| `framework/__init__.py` | Updated | Exported new classes |
| `experiment_a_real.py` | Enhanced | Full framework loading with summary |
| `experiment_b_real.py` | Enhanced | Artifact schema integration |
| `experiment_c_real.py` | Enhanced | Mitigation catalog integration |
| `MASTER_DOCUMENT.md` | Updated | Fixed project structure reference |
| `THESIS_DATA_GUIDE.md` | Updated | Fixed experiment folder reference |
| `AUDIT_REPORT.md` | Updated | Marked cleanup tasks complete |

**Deleted Folders:**
- `experiment/` (archived results to `experiment_main/results/archive/`)
- `experiment_test/` (no unique content)

---

## 10. Conclusion

The ZT-AISDLC project is **thesis-ready** with:

✅ **Independent framework value** - YAML specifications usable without experiments  
✅ **Full framework integration** - All experiments load and validate against framework  
✅ **Clean project structure** - Single authoritative experiment folder  
✅ **Comprehensive documentation** - Setup, running, and troubleshooting guides  
✅ **Defensible methodology** - Real infrastructure, baseline comparisons, statistical rigor  

---

*This document serves as the executive summary for thesis defense preparation.*
