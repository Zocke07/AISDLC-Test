#!/bin/bash
# =============================================================================
# Deploy DevSecOps Baseline (Baseline 2) — Conventional security
# =============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
K8S_DIR="${SCRIPT_DIR}/../../k8s"

echo "=== Deploying DevSecOps baseline ==="

# Create namespaces with basic separation
kubectl apply -f "${K8S_DIR}/devsecops/namespaces.yaml"

# Apply coarse RBAC
kubectl apply -f "${K8S_DIR}/devsecops/rbac.yaml"

# Apply basic NetworkPolicies (namespace-level allow/deny)
kubectl apply -f "${K8S_DIR}/devsecops/network-policies.yaml"

# Deploy workloads
kubectl apply -f "${K8S_DIR}/devsecops/"

echo "=== DevSecOps deployment complete ==="
