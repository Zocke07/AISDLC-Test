# Experiment Rerun Guide

## Prerequisites

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| NVIDIA GPU | 8 GB VRAM | 20 GB VRAM (RTX 4000 Ada) |
| RAM | 16 GB | 32 GB |
| Disk | 40 GB free | 80 GB free |
| Docker | 24.0+ | Latest |
| Python | 3.11+ | 3.11.x |
| OS | Linux / WSL2 / Windows | Ubuntu 22.04 LTS |

## Quick Start

```bash
cd experiment_main

# One-shot setup (venv, deps, JWT keys, Docker build, model pull)
chmod +x setup.sh && ./setup.sh

# Or step-by-step with Make:
make setup          # venv + deps + JWT keys
make infra-up       # Docker Compose up
make pull-models    # Pull Ollama LLMs
make check          # Verify services
make experiments    # Run all (A, B, C) with n=500
```

## Running Individual Experiments

```bash
source .venv/bin/activate

# Experiment A – Performance overhead
python scripts/run_experiments.py --experiment a --iterations 500

# Experiment B – Federated integrity
python scripts/run_experiments.py --experiment b --iterations 500

# Experiment C – Threat detection
python scripts/run_experiments.py --experiment c --iterations 500

# All three + combined summary
python scripts/run_experiments.py --all
```

## Output Structure

Each run produces a timestamped folder:

```
results/run_YYYYMMDD_HHMMSS/
├── metadata.json               # Git hash, hardware specs, config
├── raw/
│   ├── experiment_a_raw.json   # Per-request measurements
│   ├── experiment_b_raw.json   # Per-artifact verification records
│   └── experiment_c_raw.json   # Per-threat detection records
├── summary/
│   ├── experiment_a_summary.json
│   ├── experiment_b_summary.json
│   ├── experiment_c_summary.json
│   └── all_experiments_summary.json
├── logs/
│   ├── experiment.log
│   └── httpx.log
└── RUN_SUMMARY.md
```

## Traceability

Every summary statistic (mean latency, F1 score, etc.) is derived from
raw per-record data:

- `summary/experiment_a_summary.json` → `raw/experiment_a_raw.json`
- Each summary file includes a `_traceability` block with the raw file path
  and record count.

## Verifying Results

```bash
# Run unit tests (hash-chain, trust engine, crypto verifier)
make test

# Validate a previous run's raw data
python scripts/validate_results.py --run-dir results/run_YYYYMMDD_HHMMSS/
```

## Reproducing from Scratch

1. Clone the repository
2. `cd experiment_main`
3. `./setup.sh` (or `make setup && make infra-up && make pull-models`)
4. Wait ~10 minutes for services to stabilise
5. `make experiments`
6. Results appear in `results/run_<timestamp>/`

## Network Latency Simulation

Edge nodes can have simulated WAN latency injected via `tc`:

```bash
# Inject 50ms latency + 10ms jitter on edge-gateway-2
./infrastructure/simulate_network_latency.sh edge-gateway-2 50 10

# Reset
./infrastructure/simulate_network_latency.sh edge-gateway-2 0 0
```

Pre-defined profiles (used by FL experiments):
- `lan`: 2ms ± 1ms
- `metro`: 15ms ± 5ms
- `regional`: 50ms ± 15ms
- `wan`: 120ms ± 30ms
- `satellite`: 600ms ± 100ms

## Troubleshooting

| Issue | Resolution |
|-------|------------|
| `OPA: connection refused` | `docker compose -f infrastructure/docker-compose.yml restart cloud-opa` |
| `Ollama: model not found` | `make pull-models` |
| `PostgreSQL: relation does not exist` | `docker compose down -v && docker compose up -d` (resets DB) |
| `JWT key not found` | `make keys` |
| `CUDA out of memory` | Reduce concurrent edge-ollama instances in docker-compose.yml |
