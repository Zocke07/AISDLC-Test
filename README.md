# Zero-Trust MLOps Architecture for Kubernetes-based Edge AI Systems (ZTEA)

## Thesis Implementation Repository

**Title**: Design and Evaluation of a Zero-Trust MLOps Architecture for Kubernetes-based Edge AI Systems

**Degree**: Master's Thesis

---

## Abstract

This repository contains the complete implementation and experimental framework for evaluating a Zero-Trust Enforcement Architecture (ZTEA) applied to MLOps pipelines running on Kubernetes. The system targets edge AI deployment scenarios simulated via container namespaces on a single-node cluster with GPU acceleration (NVIDIA RTX 4000 Ada).

The architecture enforces continuous verification, least-privilege access, and explicit trust boundaries across the entire ML lifecycle: data ingestion, model training, artifact packaging, container registry, staging deployment, and edge inference.

## Repository Structure

```
architecture/          # Architecture design documents and diagrams
k8s/                   # All Kubernetes manifests (namespaces, RBAC, NetworkPolicies)
  ├── base/            # Shared infrastructure (namespaces, GPU plugin, monitoring)
  ├── traditional/     # Baseline 1: No security controls
  ├── devsecops/       # Baseline 2: Conventional security hardening
  └── ztea/            # Full Zero-Trust enforcement
policies/              # OPA/Gatekeeper policies, Kyverno policies, admission rules
experiments/           # Automation scripts for all experiments
  ├── infra/           # Cluster lifecycle management
  ├── deploy/          # Deployment scripts per configuration
  ├── workloads/       # Training, inference, load testing
  ├── attacks/         # Attack scenario implementations
  ├── collect/         # Metrics collection and export
  └── teardown/        # Environment cleanup
attack-scenarios/      # Attack scenario documentation and manifests
evaluation/            # Evaluation framework, statistical analysis, results
src/                   # Source code (training, inference, data pipeline)
thesis-docs/           # Formal thesis documents (threat model, formal model)
references/            # Salvaged reference materials from prior work
_legacy-aisdlc/       # Archived original AISDLC framework (preserved for history)
```

## Prerequisites

- Docker Desktop or containerd runtime
- kind (Kubernetes in Docker) or k3s
- kubectl v1.28+
- Helm v3.13+
- NVIDIA Container Toolkit (for GPU scheduling)
- NVIDIA RTX 4000 Ada GPU
- Python 3.11+
- Cosign (Sigstore)
- Tekton CLI (tkn)

## Quick Start

```bash
# 1. Set up cluster with GPU support
./experiments/infra/cluster-setup.sh

# 2. Run full experiment suite (all 3 configurations)
./experiments/run-all.sh

# 3. Collect and export results
./experiments/collect/export-results.sh

# 4. Tear down
./experiments/infra/cluster-teardown.sh
```

## Configurations Under Test

| Configuration | Description |
|---|---|
| **Traditional** | Vanilla Kubernetes MLOps pipeline. No security controls. |
| **DevSecOps** | Conventional hardening: basic RBAC, image scanning, namespace separation. |
| **ZTEA** | Full Zero-Trust: SPIFFE/SPIRE, mTLS, Cosign, Gatekeeper, Falco, Cilium, default-deny NetworkPolicy. |

## Datasets

- **Primary**: CIFAR-10 (Krizhevsky, 2009) — 60,000 32x32 color images, 10 classes
- **Secondary**: Fashion-MNIST (Xiao et al., 2017) — 70,000 28x28 grayscale images, 10 classes

No synthetic or fabricated data is used.

## License

Academic use. See thesis document for full terms.
