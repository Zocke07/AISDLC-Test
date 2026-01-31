# ZT-AISDLC Thesis Experiment

> **Master's Thesis**: Integrating Zero-Trust Principles into the AI Software Development Life Cycle for Federated Edge AI Systems

This is the **authoritative experimental implementation** for the thesis. It consolidates the Docker infrastructure and experiment orchestration into a single, clean folder.

## Architecture Overview

```
experiment_main/
├── infrastructure/           # Docker-based ZT-AISDLC system
│   ├── docker-compose.yml   # 16-container federated lab
│   ├── gateway/             # ZT-AISDLC FastAPI gateway (built into Docker)
│   └── config/              # OPA policies, database init
│
├── experiments/             # Thesis experiment implementations
│   ├── experiment_a_real.py # RQ1: Performance overhead
│   ├── experiment_b_real.py # RQ2: Federated integrity
│   └── experiment_c_real.py # RQ3: Threat detection
│
├── clients/                 # HTTP clients for Docker services
│   ├── zt_gateway_client.py # ZT Gateway API client
│   ├── ollama_client.py     # Direct LLM client (baseline)
│   ├── opa_client.py        # OPA policy client
│   └── docker_client.py     # Docker service manager
│
├── baselines/               # Comparison frameworks
│   ├── nist_baseline.py     # NIST SSDF + AI RMF
│   └── microsoft_baseline.py# Microsoft SDL for AI
│
├── scripts/                 # Entry points
│   └── run_experiments.py   # Main experiment runner
│
├── configs/
│   └── config.yaml          # Experiment configuration
│
├── requirements.txt         # Python dependencies
├── start_docker.bat         # Windows startup script
├── start_docker.sh          # Linux/Mac startup script
└── results/                 # Output directory
```

## Quick Start

### 1. Start Docker Infrastructure

**Windows:**
```batch
start_docker.bat
```

**Linux/Mac:**
```bash
chmod +x start_docker.sh
./start_docker.sh
```

**Or manually:**
```bash
cd experiment_main/infrastructure
docker-compose up -d

# Wait for services (first run downloads ~4GB of LLM models)
# Check status:
docker ps --format "table {{.Names}}\t{{.Status}}"
```

### 2. Install Python Dependencies

```bash
cd experiment_main
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

### 3. Run Experiments

```bash
# Check Docker services first
python scripts/run_experiments.py --check-services

# Run all experiments
python scripts/run_experiments.py --all

# Or run individually
python scripts/run_experiments.py --experiment a --iterations 100
python scripts/run_experiments.py --experiment b
python scripts/run_experiments.py --experiment c
```

## Research Questions Mapping

| Experiment | Research Question | Metrics |
|------------|------------------|---------|
| A | RQ1: Performance overhead of continuous ZT enforcement | Latency (ms), throughput, overhead % |
| B | RQ2: Cryptographic artifact integrity in federated systems | Detection rate, cross-node verification |
| C | RQ3: Edge-specific AI threat mitigation | Precision, recall, F1-score, OWASP coverage |

## Framework Integration

This experiment uses components from the main ZT-AISDLC framework:

| Framework Component | Usage |
|---------------------|-------|
| `subjects/` | Subject identity definitions (developer, architect, etc.) |
| `trust-boundaries/` | Trust boundary policies for each SDLC phase |
| `threat-model/` | OWASP LLM Top 10 threat taxonomy |
| `policies/` | OPA policy templates |

## Docker Services

| Service | Port | Purpose |
|---------|------|---------|
| zt-cloud-gateway | 8000 | Central policy aggregator |
| zt-cloud-opa | 8181 | Open Policy Agent |
| zt-cloud-postgres | 5432 | Audit log database |
| zt-edge-gateway-1..5 | 8001-8005 | Edge ZT gateways |
| zt-edge-ollama-1..5 | 11434-11438 | LLM inference (Phi-3 Mini) |

## Thesis Defense Ready

This implementation provides:
- **Real measurements** through actual Docker containers
- **Statistical rigor** with confidence intervals and p-values
- **Reproducibility** via configuration files and random seeds
- **Publication-ready outputs** in LaTeX format
