# Federated Learning Infrastructure

Core federated learning components for ZT-AI-SDLC experiments.

## Sub-modules

### `aggregation/`
Aggregation algorithms:
- `fedavg.py` — Standard Federated Averaging (used in both baseline and ZT)
- `krum.py` — Byzantine-tolerant Multi-Krum selection
- `trimmed_mean.py` — Coordinate-wise trimmed mean
- `trust_weighted.py` — **ZT-specific**: trust-score-weighted aggregation

### `node/`
Edge node components:
- `edge_node.py` — Local training client
- `node_identity.py` — Node certificate and identity management
- `update_signer.py` — Gradient/model update signing

### `validation/`
6-gate validation pipeline:
- Gates 1-6 implementing the update validation policy

### `server/`
Aggregation server:
- `aggregation_server.py` — Central coordination and trust management
- `model_store.py` — Secure model artifact storage
