# Trust Engine

The trust engine provides continuous runtime trust evaluation for all entities in the ZT-AI-SDLC framework.

## Components

- `trust_scorer.py` — Computes and updates trust scores using exponential moving average
- `anomaly_detector.py` — Detects statistical anomalies in model updates and node behavior  
- `trust_store.py` — Persists trust state across rounds with full history

## Trust Score Model

```
T_node(t) = α · T_node(t-1) + (1-α) · V(t)

α = 0.7 (configurable)
V(t) = verification outcome for round t

Thresholds (from policy_engine/policies/trust_thresholds.yaml):
  ≥ 0.8 → Full participation
  0.5–0.8 → Restricted (extra validation)
  < 0.5 → Quarantined
```
