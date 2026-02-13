# ZT-AISDLC Thesis Experiment

> **Master's Thesis**: Integrating Zero-Trust Principles into the AI Software Development Life Cycle for Federated Edge AI Systems

This is the **authoritative experimental implementation** for the thesis. It consolidates the Docker infrastructure and experiment orchestration into a single, clean folder.

## Version 2.1.0 (Improved)

### Key Improvements
- **Sample Size**: 500 iterations per experiment (increased from 50-100 for statistical power)
- **External Datasets**: garak, PromptInject (NeurIPS 2022), CodeSearchNet
- **Statistical Analysis**: Wilcoxon, Mann-Whitney U, McNemar's tests
- **Effect Sizes**: Cohen's d with interpretation (negligible/small/medium/large)
- **Confidence Intervals**: 95% bootstrap CI on all key metrics

## Architecture Overview

```
experiment_main/
├── infrastructure/           # Docker-based ZT-AISDLC system
│   ├── docker-compose.yml   # 16-container federated lab
│   ├── gateway/             # ZT-AISDLC FastAPI gateway (built into Docker)
│   └── config/              # OPA policies, database init
│
├── experiments/             # Thesis experiment implementations
│   ├── experiment_a_real.py # RQ1: Performance overhead (+ statistical analysis)
│   ├── experiment_b_real.py # RQ2: Federated integrity (+ CodeSearchNet)
│   └── experiment_c_real.py # RQ3: Threat detection (+ garak/PromptInject)
│
├── clients/                 # HTTP clients for Docker services
│   ├── zt_gateway_client.py # ZT Gateway API client
│   ├── ollama_client.py     # Direct LLM client (baseline)
│   ├── opa_client.py        # OPA policy client
│   └── docker_client.py     # Docker service manager
│
├── baselines/               # Comparison frameworks
│   ├── direct_inference.py  # Baseline A: No security controls
│   ├── static_rbac.py       # Baseline B: Static RBAC + session auth
│   ├── rate_limited_gateway.py # Baseline C: Fixed rate-limit + API-key
│   └── garak_baseline.py    # NVIDIA garak (peer-reviewed)
│
├── utils/                   # Thesis-grade utilities
│   └── statistical_analysis.py  # Wilcoxon, Mann-Whitney, Cohen's d, CI
│
├── data/                    # External datasets
│   └── external_datasets/   # garak, PromptInject, CodeSearchNet loaders
│
├── scripts/                 # Entry points
│   └── run_experiments.py   # Main experiment runner (v2.1.0)
│
├── configs/
│   └── config.yaml          # Experiment configuration
│
├── requirements.txt         # Python dependencies
├── start_docker.bat         # Windows startup script
├── start_docker.sh          # Linux/Mac startup script
└── results/                 # Output directory
```

---

## How-to-Run Guide (Step-by-Step)

### Prerequisites

| Requirement | Version | Notes |
|-------------|---------|-------|
| Docker Desktop | 4.0+ | With WSL2 backend on Windows |
| Python | 3.10+ | With pip |
| RAM | 16GB+ | 32GB recommended |
| Disk | 50GB+ | For LLM models and containers |
| GPU (Optional) | NVIDIA CUDA | For faster LLM inference |

---

### Step 1: Clone and Navigate

```bash
# Clone the repository
git clone <repository-url>
cd ZT-AISDLC/experiment_main
```

---

### Step 2: Start Docker Infrastructure

The experiment requires a 16-container federated lab environment.

**Windows (PowerShell):**
```powershell
# Option 1: Use the startup script
.\start_docker.bat

# Option 2: Manual startup
cd infrastructure
docker-compose up -d

# Wait for services to initialize (5-10 minutes on first run)
# The LLM models (~4GB) will be downloaded automatically
```

**Linux/Mac:**
```bash
chmod +x start_docker.sh
./start_docker.sh

# Or manually:
cd infrastructure
docker-compose up -d
```

**Verify Services:**
```bash
# Check all containers are running
docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"

# Expected output: 16 containers (cloud + 5 edge nodes)
```

---

### Step 3: Install Python Dependencies

```bash
cd experiment_main

# Create virtual environment
python -m venv .venv

# Activate (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# Activate (Linux/Mac)
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

**Key Dependencies:**
- `scipy>=1.10.0` - Statistical tests (Wilcoxon, Mann-Whitney)
- `scikit-learn>=1.2.0` - Metrics and validation
- `httpx>=0.26.0` - HTTP client for Docker services
- `docker>=7.0.0` - Docker SDK for service management

---

### Step 4: Verify Services Are Ready

```bash
python scripts/run_experiments.py --check-services
```

**Expected Output:**
```
============================================================
CHECKING DOCKER SERVICES
============================================================
[OK] Cloud ZT Gateway (zt-cloud-gateway): RUNNING
[OK] OPA Policy Server (zt-cloud-opa): RUNNING
[OK] PostgreSQL Database (zt-cloud-postgres): RUNNING
[OK] Edge Gateway 1 (zt-edge-gateway-1): RUNNING
[OK] Ollama (Edge 1) (zt-edge-ollama-1): RUNNING
------------------------------------------------------------
All required services are healthy!
```

---

### Step 5: Run Experiments

#### Option A: Run All Experiments (Recommended for Thesis)

```bash
# Full thesis-grade run (500 iterations each, ~2-4 hours)
python scripts/run_experiments.py --all

# With explicit iterations
python scripts/run_experiments.py --all --iterations 500
```

#### Option B: Run Individual Experiments

```bash
# Experiment A: Performance Overhead (RQ1)
python scripts/run_experiments.py --experiment a --iterations 500

# Experiment B: Federated Integrity (RQ2)
python scripts/run_experiments.py --experiment b --iterations 500

# Experiment C: Threat Detection (RQ3)
python scripts/run_experiments.py --experiment c --iterations 500
```

#### Option C: Quick Test (for Debugging)

```bash
# Run with 50 iterations (faster, ~10-20 minutes)
python scripts/run_experiments.py --experiment a --quick-test
python scripts/run_experiments.py --experiment b --quick-test
python scripts/run_experiments.py --experiment c --quick-test
```

#### Option D: Disable External Datasets

```bash
# Use only built-in test data (not recommended for thesis)
python scripts/run_experiments.py --experiment c --no-use-external-datasets
```

---

### Step 6: Review Results

Results are saved to `results/` directory:

```
results/
├── experiment_a_20260201_143052.json    # Performance results
├── experiment_b_20260201_150312.json    # Integrity results
├── experiment_c_20260201_153845.json    # Threat detection results
├── all_experiments_20260201_160000.json # Combined results
└── experiment_run_20260201_143052.log   # Execution log
```

**Sample Output (Experiment A):**
```
============================================================
EXPERIMENT A RESULTS (REAL MEASUREMENTS)
------------------------------------------------------------

ZT-AISDLC:
  Mean Latency: 245.32ms [238.15ms, 252.49ms]
  P95 Latency: 312.45 ms
  Success Rate: 100.0%

Direct_Ollama:
  Mean Latency: 198.45ms [192.30ms, 204.60ms]
  P95 Latency: 267.12 ms
  Success Rate: 100.0%

STATISTICAL SIGNIFICANCE ANALYSIS
============================================================

  Mann-Whitney U Tests (latency comparison):

    ZT-AISDLC vs Direct Ollama:
      U-statistic: 156234.00
      p-value: 2.34e-15
      Effect size (r): 0.412
      Significant: True

  Cohen's d Effect Sizes:
    ZT-AISDLC vs Direct: d=0.523 (medium)
```

---

### Command Reference

| Command | Description |
|---------|-------------|
| `--check-services` | Verify Docker services are running |
| `--all` / `-a` | Run all three experiments |
| `--experiment a/b/c` | Run specific experiment |
| `--iterations N` / `-n N` | Number of iterations (default: 500) |
| `--quick-test` | Use 50 iterations for fast testing |
| `--use-external-datasets` | Use garak/PromptInject/CodeSearchNet (default: True) |

---

## Research Questions Mapping

| Experiment | Research Question | Metrics | External Data |
|------------|------------------|---------|---------------|
| A | RQ1: Performance overhead of continuous ZT enforcement | Latency (ms), throughput, overhead % | - |
| B | RQ2: Cryptographic artifact integrity in federated systems | Detection rate, verification time | CodeSearchNet |
| C | RQ3: Edge-specific AI threat mitigation | Precision, recall, F1-score | garak, PromptInject |

---

## Statistical Analysis Output

Each experiment now includes thesis-grade statistical analysis:

### Experiment A (Performance)
- **Mann-Whitney U test**: Compares latency distributions between frameworks
- **Wilcoxon signed-rank test**: Paired comparison (same prompts)
- **Cohen's d**: Effect size with interpretation (negligible/small/medium/large)
- **95% CI**: Bootstrap confidence intervals on mean latency

### Experiment B (Integrity)
- **Mann-Whitney U test**: Verification time comparisons
- **McNemar's test**: Detection accuracy comparison (paired binary outcomes)
- **Cohen's d**: Effect size for verification times
- **95% CI**: Confidence intervals on accuracy, precision, recall

### Experiment C (Threat Detection)
- **McNemar's test**: ZT-AISDLC vs garak baseline detection
- **Cohen's d**: Effect size for detection rates
- **95% CI**: Confidence intervals on accuracy metrics

---

## Docker Services Reference

| Service | Port | Purpose |
|---------|------|---------|
| zt-cloud-gateway | 8000 | Central policy aggregator & decision point |
| zt-cloud-opa | 8181 | Open Policy Agent (REGO policies) |
| zt-cloud-postgres | 5432 | Audit log & artifact metadata database |
| zt-cloud-elasticsearch | 9200 | Audit log search & analytics |
| zt-prometheus | 9090 | Metrics collection |
| zt-grafana | 3000 | Monitoring dashboards |
| zt-edge-gateway-1..5 | 8001-8005 | Edge ZT gateways (policy enforcement) |
| zt-edge-ollama-1..5 | 11434-11438 | LLM inference (Phi-3 Mini) |

**Total: 16 containers** (6 cloud services + 5 edge gateways + 5 edge LLMs)

---

## Troubleshooting

### Services Not Starting
```bash
# Check Docker logs
docker-compose -f infrastructure/docker-compose.yml logs

# Restart all services
docker-compose -f infrastructure/docker-compose.yml down
docker-compose -f infrastructure/docker-compose.yml up -d
```

### LLM Model Not Loaded
```bash
# Manually pull the model
docker exec -it zt-edge-ollama-1 ollama pull phi3:mini
```

### Out of Memory
- Reduce iterations: `--iterations 200`
- Use quick test: `--quick-test`
- Increase Docker memory allocation in Docker Desktop settings

### Permission Errors (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## Framework–Experiment Integration Map

This table shows which framework YAML specifications are consumed by each experiment:

| Framework Component | Experiment A | Experiment B | Experiment C |
|---------------------|--------------|--------------|--------------|
| `subjects/developer-subject.yaml` | ✅ Primary subject | — | ✅ For code generation |
| `subjects/verifier-subject.yaml` | — | ✅ Primary subject | — |
| `trust-boundaries/implementation-boundary.yaml` | ✅ Primary boundary | — | ✅ Context |
| `trust-boundaries/verification-boundary.yaml` | — | ✅ Primary boundary | — |
| `threat-model/threat-taxonomy.yaml` | — | — | ✅ Threat mapping |
| `threat-model/mitigation-catalog.yaml` | — | — | ✅ Control mapping |
| `artifacts/artifact-schema.yaml` | — | ✅ Schema reference | — |

Before each experiment request, the framework validates:
1. Subject identity is loaded from YAML
2. Subject has required capabilities for the boundary
3. Subject's trust score meets minimum threshold

---

## Assumptions and Limitations

1. **Hardware:** Experiments assume GPU availability for LLM inference. CPU-only execution is significantly slower.
2. **Network:** All Docker containers run on the same host (localhost). Use `infrastructure/simulate_network_latency.sh` (Linux) or `.bat` (Windows) to inject realistic latency.
3. **LLM Model:** Uses `phi3:mini` for tractable runtimes. Production would use larger models.
4. **Trust Scores:** Initial trust scores are 0.0 (zero trust); subjects earn trust through attestation. Access thresholds (e.g., 0.5 for code generation) are separate from initial scores.
5. **Scale:** 500 iterations per experiment. Production validation would require larger scales.
6. **Attack Coverage:** Threat database covers common LLM attacks (OWASP LLM Top 10) but may not include novel threats.
7. **Baseline Fidelity:** Baselines implement concrete, technically distinct security postures (no controls, static RBAC, fixed rate-limiting) rather than interpreting process frameworks like NIST SSDF or Microsoft SDL that have no executable implementations. See `baselines/` module docstrings.

### Threats to Validity

- **Internal:** Warmup phases mitigate cold-start effects. Multiple runs improve reliability.
- **External:** Results may not generalize to different LLM models, hardware, or geographic distribution.
- **Construct:** Baselines implement specific, technically distinct security postures (no auth, static RBAC, fixed rate-limiting) to isolate the contribution of continuous ZT. They are not process-framework compliance tests.

---

## Thesis Data Preparation

### Metrics Reference

| Experiment | Key Metric | Target | Meaning |
|------------|-----------|--------|---------|
| A (Performance) | Overhead % | <20% | ZT latency vs. baseline |
| B (Integrity) | Recall | >95% | Tampering detection rate |
| C (Threats) | Recall | >80% | OWASP threat detection |

### Creating Visualizations

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('results/thesis_ready/experiment_a_data.csv')
df.plot(x='Framework', y='Mean_Latency_ms', kind='bar', yerr='Std_Latency_ms')
plt.savefig('figures/exp_a.pdf', dpi=300)
```

### LaTeX Integration

```latex
\section{Results}
\input{results/thesis_ready/thesis_tables.tex}

\begin{figure}[h]
  \includegraphics[width=0.8\textwidth]{figures/exp_a.pdf}
  \caption{Performance overhead comparison}
\end{figure}
```

---

## Thesis Defense Ready

This implementation provides:
- ✅ **Real measurements** through actual Docker containers
- ✅ **Statistical rigor** with p-values, effect sizes, and confidence intervals
- ✅ **External datasets** from peer-reviewed academic sources
- ✅ **Reproducibility** via configuration files and random seeds
- ✅ **Publication-ready outputs** in JSON format for LaTeX integration
