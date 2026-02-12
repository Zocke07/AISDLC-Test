# Baseline Implementation

Standard Federated Learning (FedAvg) implementation **without** Zero-Trust controls.

## Purpose

This serves as the **controlled comparison** against ZT-AI-SDLC.  
The baseline uses identical:
- Model architecture (MLP)
- Dataset (CICIDS2017)
- Topology (5 nodes, 2 malicious)
- Training hyperparameters
- Attack scenarios

The **only** difference: no Zero-Trust pipeline (no identity verification,
no trust scoring, no validation gates, no artifact signing).

## Comparison Framework

The baseline is **not a fictional framework**. It implements standard FedAvg
as described in:

> McMahan, B., et al. "Communication-Efficient Learning of Deep Networks
> from Decentralized Data." AISTATS 2017.

This is the most widely cited federated learning aggregation algorithm and
represents the current default approach without security enhancements.

## Files

| File | Description |
|------|-------------|
| `baseline_fedavg.py` | Standard FedAvg aggregation (reuses `federated/aggregation/fedavg.py`) |
| `baseline_server.py` | Minimal aggregation server without ZT |
| `baseline_node.py` | Edge node without identity/signing |
| `docker-compose.baseline.yml` | Docker topology matching ZT experiment |

## Running

```bash
python -m experiments.run_experiment --config experiments/configs/experiment_baseline.yaml
```

Or via Docker:
```bash
docker compose -f baseline/docker-compose.baseline.yml up --build
```
