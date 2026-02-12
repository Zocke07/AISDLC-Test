#!/bin/bash
# =============================================================================
# Deploy Traditional MLOps (Baseline 1) — No security controls
# =============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
K8S_DIR="${SCRIPT_DIR}/../../k8s"

echo "=== Deploying Traditional MLOps (no security) ==="

# Create flat namespace structure (minimal separation)
kubectl create namespace mlops-traditional --dry-run=client -o yaml | kubectl apply -f -

# Deploy all components into single namespace
# No NetworkPolicies
# No RBAC restrictions (default SA)
# No image signing
# No admission controllers

kubectl apply -f "${K8S_DIR}/traditional/" --namespace mlops-traditional

echo "=== Traditional deployment complete ==="
