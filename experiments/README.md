# Experiments

Automated experiment infrastructure for ZT-AI-SDLC evaluation.

## Contents

- `docker/` — Docker topology (Dockerfiles + docker-compose)
- `attacks/` — Scripted attack implementations
- `configs/` — YAML experiment configurations
- `metrics/` — Metric collection and statistical analysis
- `run_experiment.py` — Master experiment runner
- `run_all.sh` — Full automated pipeline

## Reproducibility

All experiments are:
- **Seeded** — Fixed random seeds for deterministic results
- **Containerized** — Docker-based for environment consistency
- **Logged** — Full metrics, trust scores, and audit trails saved
- **Automated** — Single-script execution with no manual steps
