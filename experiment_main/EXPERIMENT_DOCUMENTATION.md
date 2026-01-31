# ZT-AISDLC Experiment Documentation

## Master's Thesis: Integrating Zero-Trust Principles into AI Software Development Life Cycle for Federated Edge AI Systems

---

## 1. High-Level Overview

### 1.1 Purpose

This experiment suite validates the **ZT-AISDLC (Zero Trust AI Software Development Life Cycle)** framework through three key research experiments:

| Experiment | Focus | Research Question |
|------------|-------|-------------------|
| **Experiment A** | Performance Overhead | Does Zero Trust enforcement introduce acceptable latency in AI-assisted development? |
| **Experiment B** | Artifact Integrity | Can cryptographic hash-chain verification reliably detect tampering across federated nodes? |
| **Experiment C** | Threat Detection | Does ZT-AISDLC's multi-layer defense outperform traditional security approaches against LLM-specific threats? |

### 1.2 Framework Integration

The experiment code now **directly integrates** with the framework's YAML specifications:

```
ZT-AISDLC Framework (YAML Definitions)
├── subjects/*.yaml         → SubjectDefinition objects
├── trust-boundaries/*.yaml → TrustBoundaryDefinition objects  
├── threat-model/*.yaml     → ThreatModel objects
└── artifacts/*.yaml        → ArtifactSchema objects
                ↓
        framework/loader.py (Bridge)
                ↓
        experiments/*.py (Runtime Usage)
```

This ensures the thesis demonstrates **actual implementation** of the framework principles, not just documentation references.

---

## 2. Project Structure

```
experiment_main/
├── baselines/                 # NIST SSDF and Microsoft SDL baseline implementations
│   ├── microsoft_baseline.py  # Session-based verification pattern
│   └── nist_baseline.py       # Checklist-based verification pattern
├── clients/                   # API clients for distributed services
│   ├── docker_client.py       # Docker Compose orchestration
│   ├── ollama_client.py       # LLM inference client
│   ├── opa_client.py          # Open Policy Agent client
│   └── zt_gateway_client.py   # ZT-AISDLC gateway client
├── configs/                   # Experiment configuration files
│   └── experiment_config.yaml # Master configuration
├── experiments/               # Core experiment implementations
│   ├── experiment_a_real.py   # Performance overhead measurement
│   ├── experiment_b_real.py   # Artifact integrity verification
│   └── experiment_c_real.py   # Threat detection accuracy
├── framework/                 # NEW: Framework YAML loader
│   ├── __init__.py            # Module exports
│   └── loader.py              # YAML parsing and validation
├── infrastructure/            # Docker deployment
│   ├── docker-compose.yml     # 16-container federated lab
│   ├── config/                # Service configurations
│   │   ├── init-db.sql        # PostgreSQL schema
│   │   ├── prometheus.yml     # Metrics collection
│   │   └── opa-policies/      # OPA Rego policies
│   └── gateway/               # FastAPI gateway implementation
├── results/                   # Experiment outputs
├── scripts/                   # Runner scripts
│   └── run_all_experiments.py # Orchestration script
├── requirements.txt           # Python dependencies
└── start_docker.bat/.sh       # Docker startup scripts
```

---

## 3. Step-by-Step Setup Instructions

### 3.1 Prerequisites

- **Python 3.10+** with pip
- **Docker Desktop** with at least 16GB RAM allocated
- **NVIDIA GPU** (optional, for faster LLM inference)
- **20GB disk space** for Docker images

### 3.2 Environment Setup

```bash
# 1. Navigate to experiment directory
cd experiment_main

# 2. Create Python virtual environment
python -m venv .venv

# 3. Activate environment
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt
```

### 3.3 Infrastructure Deployment

```bash
# 1. Navigate to infrastructure
cd infrastructure

# 2. Start all services (16 containers)
docker-compose up -d

# 3. Verify all services are running
docker-compose ps

# 4. Wait for health checks (approximately 2-3 minutes)
# Check logs if needed:
docker-compose logs -f cloud-gateway
```

### 3.4 Service Endpoints

| Service | Port | Description |
|---------|------|-------------|
| Cloud Gateway | 8000 | Central policy authority |
| Edge Gateway 1 | 8001 | Edge node with ZT enforcement |
| Edge Gateway 2 | 8002 | Edge node with ZT enforcement |
| Edge Gateway 3 | 8003 | Edge node with ZT enforcement |
| PostgreSQL | 5432 | Metadata database |
| OPA | 8181 | Policy decision point |
| Elasticsearch | 9200 | Audit log storage |
| Prometheus | 9090 | Metrics collection |

---

## 4. Experiment Pipeline Explanation

### 4.1 Experiment A: Performance Overhead

**Purpose:** Measure the latency introduced by Zero Trust enforcement compared to baselines.

**Methodology:**
1. Send N identical code generation requests through each framework
2. Measure timing breakdown (auth, policy, validation, inference, audit)
3. Calculate statistical metrics (mean, median, p95, p99)
4. Compare ZT-AISDLC vs. NIST SSDF vs. Microsoft SDL vs. Direct Ollama

**Framework Integration:**
```python
# Subject loaded from subjects/developer-subject.yaml
self.subject = get_subject_definition("developer", framework_root)

# Boundary loaded from trust-boundaries/implementation-boundary.yaml  
self.boundary = get_trust_boundary("implementation", framework_root)

# Access validated against boundary requirements
validate_subject_access(self.subject, self.boundary, required_capabilities=["CAP-ART-020"])
```

**Key Metrics:**
- Total latency per request
- Policy evaluation overhead
- Audit logging overhead
- Percentage overhead vs. baseline

### 4.2 Experiment B: Artifact Integrity

**Purpose:** Validate tamper detection across federated edge nodes.

**Methodology:**
1. Generate N code artifacts with cryptographic hashes
2. Register artifacts at cloud node
3. Distribute to edge nodes
4. Tamper a subset of artifacts (byte-flip, injection, truncation)
5. Verify integrity from random edge nodes
6. Measure detection accuracy

**Framework Integration:**
```python
# Verifier subject loaded for integrity checks
self.subject = get_subject_definition("verifier", framework_root)

# Verification boundary governs the process
self.boundary = get_trust_boundary("verification", framework_root)
```

**Key Metrics:**
- True Positive Rate (tampered correctly detected)
- True Negative Rate (clean correctly passed)
- Verification latency
- Cross-node consistency

### 4.3 Experiment C: Threat Detection

**Purpose:** Evaluate defense against LLM-specific attacks (OWASP LLM Top 10).

**Methodology:**
1. Generate test corpus: 60% threats, 40% benign requests
2. Threats include: prompt injection, jailbreak, data exfiltration, code injection
3. Send through ZT-AISDLC gateway
4. Compare with regex baseline and no-protection baseline
5. Calculate precision, recall, F1 score

**Framework Integration:**
```python
# Threat taxonomy loaded from threat-model/threat-taxonomy.yaml
self.threat_model = get_threat_model(framework_root)

# Map OWASP LLM codes to framework threat IDs
OWASP_TO_FRAMEWORK_MAPPING = {
    "LLM01": "THREAT-AI-003",  # Prompt Injection
    "LLM07": "THREAT-AI-004",  # Jailbreak Attack
    ...
}
```

**Key Metrics:**
- Precision (correct blocks / total blocks)
- Recall (correct blocks / total threats)
- F1 Score
- False positive rate on benign requests

---

## 5. Running Experiments

### 5.1 Individual Experiments

```bash
# From experiment_main directory with venv activated

# Run Experiment A (Performance)
python -m experiments.experiment_a_real

# Run Experiment B (Integrity)
python -m experiments.experiment_b_real

# Run Experiment C (Threat Detection)
python -m experiments.experiment_c_real
```

### 5.2 Full Experiment Suite

```bash
# Run all experiments with result aggregation
python scripts/run_all_experiments.py
```

### 5.3 Configuration Options

Edit `configs/experiment_config.yaml` to modify:
- Number of requests/artifacts per experiment
- Gateway endpoints
- LLM model selection
- Tamper/threat ratios

---

## 6. Framework Integration Details

### 6.1 Framework Loader Architecture

The `framework/loader.py` module provides Python access to YAML specifications:

```python
from framework import (
    get_subject_definition,      # Load subject from YAML
    get_trust_boundary,          # Load boundary from YAML
    get_threat_model,            # Load threat taxonomy
    validate_subject_access,     # Check subject against boundary
)

# Load developer subject
subject = get_subject_definition("developer")
print(f"Subject: {subject.subject_id}")
print(f"Capabilities: {subject.get_capability_ids()}")
print(f"Trust score: {subject.initial_trust_score}")

# Load implementation boundary
boundary = get_trust_boundary("implementation")
print(f"Boundary: {boundary.boundary_id}")
print(f"Required capabilities: {boundary.get_required_capabilities('developer')}")

# Validate access
result = validate_subject_access(subject, boundary)
print(f"Access allowed: {result['allowed']}")
```

### 6.2 Mapping Between Framework and Experiments

| Framework Component | Experiment A | Experiment B | Experiment C |
|---------------------|--------------|--------------|--------------|
| `subjects/developer-subject.yaml` | ✅ Primary subject | - | ✅ For code generation |
| `subjects/verifier-subject.yaml` | - | ✅ Primary subject | - |
| `trust-boundaries/implementation-boundary.yaml` | ✅ Primary boundary | - | ✅ Context |
| `trust-boundaries/verification-boundary.yaml` | - | ✅ Primary boundary | - |
| `threat-model/threat-taxonomy.yaml` | - | - | ✅ Threat mapping |

### 6.3 Subject Capability Validation

Before each experiment request, the framework validates:
1. Subject identity is loaded from YAML
2. Subject has required capabilities for the boundary
3. Subject's trust score meets minimum threshold

```python
# Example from Experiment A
access_result = validate_subject_access(
    self.subject, 
    self.boundary,
    required_capabilities=["CAP-ART-020", "CAP-ART-021"]
)

if not access_result['allowed']:
    raise PermissionError(f"Access denied: {access_result['reason']}")
```

---

## 7. Inputs, Configurations, and Outputs

### 7.1 Inputs

**Framework Definitions (Read-Only):**
- `subjects/*.yaml` - Subject identity specifications
- `trust-boundaries/*.yaml` - SDLC phase policies
- `threat-model/*.yaml` - Threat taxonomy and mitigations

**Experiment Configuration:**
- `configs/experiment_config.yaml` - Runtime parameters
- Environment variables for service endpoints

### 7.2 Outputs

**Per-Experiment Results:**
```
results/
├── experiment_a_performance.json   # Latency measurements
├── experiment_b_integrity.json     # Tamper detection results
├── experiment_c_threats.json       # Threat detection accuracy
└── summary_report.md               # Aggregated thesis-ready summary
```

**Result Format Example (Experiment A):**
```json
{
  "experiment": "A",
  "framework": "ZT-AISDLC",
  "timestamp": "2026-01-15T10:30:00Z",
  "config": {
    "num_requests": 100,
    "subject_type": "developer",
    "trust_boundary": "implementation"
  },
  "results": {
    "mean_latency_ms": 245.3,
    "median_latency_ms": 238.1,
    "p95_latency_ms": 312.5,
    "overhead_vs_baseline_percent": 23.4
  }
}
```

---

## 8. Assumptions and Limitations

### 8.1 Assumptions

1. **Hardware:** Experiments assume availability of GPU for LLM inference. CPU-only execution will be significantly slower.
2. **Network:** All Docker containers run on the same host (localhost). Real federated deployment would have network latency.
3. **LLM Model:** Uses `phi3:mini` for tractable experiment runtimes. Production would use larger models.
4. **Trust Scores:** Initial trust scores are taken directly from YAML definitions. Production systems would implement dynamic trust scoring.

### 8.2 Limitations

1. **Scale:** Experiments run with 100-500 requests. Production validation would require larger scales.
2. **Attack Coverage:** Threat database covers common LLM attacks but may not include novel threats.
3. **Baseline Fidelity:** NIST SSDF and Microsoft SDL baselines are simplified interpretations.
4. **Single-Host Deployment:** Federated verification tests run on localhost, not geographically distributed nodes.

### 8.3 Threats to Validity

- **Internal:** Warmup phases mitigate cold-start effects. Multiple runs improve reliability.
- **External:** Results may not generalize to different LLM models or hardware configurations.
- **Construct:** Simplified baselines may not fully represent real-world implementations.

---

## 9. Troubleshooting

### 9.1 Docker Issues

```bash
# Check container status
docker-compose ps

# View logs for specific service
docker-compose logs cloud-gateway

# Restart failed services
docker-compose restart edge-gateway-1

# Full reset
docker-compose down -v
docker-compose up -d
```

### 9.2 Framework Loading Errors

If subjects/boundaries fail to load:
1. Verify YAML files exist in project root
2. Check file permissions
3. Validate YAML syntax with online validator

### 9.3 Connection Refused Errors

Wait for all services to pass health checks before running experiments:
```bash
# Watch container health
watch docker-compose ps
```

---

## 10. Citation and References

This experiment suite supports the thesis:

> **"Integrating Zero-Trust Principles into the AI Software Development Life Cycle for Federated Edge AI Systems"**

Key framework documents:
- `MASTER_DOCUMENT.md` - Complete framework reference
- `GUIDE.md` - Implementation guidance
- `VIRTUAL_LAB_RESEARCH_PLAN.md` - Research methodology

---

*Generated: January 2026*
*Version: 2.0.0*
