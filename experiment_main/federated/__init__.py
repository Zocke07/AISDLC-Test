"""
Federated Learning – Package
=============================
True Federated Averaging (FedAvg) implementation for the
Continuous Zero-Trust Federated Edge AI framework.

Components:
    fed_server   – FL aggregation server (FedAvg + secure aggregation)
    fed_client   – Edge-node FL client (local training + model upload)
    models       – Neural network architectures used in FL
    secure_agg   – Signed model updates, hash verification, optional DP
    network_sim  – WAN latency / partition / dropout simulation
"""
