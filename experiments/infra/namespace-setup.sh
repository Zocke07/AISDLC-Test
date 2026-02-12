#!/bin/bash
# =============================================================================
# Namespace Setup — Create all namespaces for the experiment
# =============================================================================
set -euo pipefail

NAMESPACES=(
  "cicd"
  "training"
  "mlops"
  "staging"
  "edge-node-1"
  "edge-node-2"
  "edge-node-3"
  "monitoring"
)

echo "=== Creating namespaces ==="
for ns in "${NAMESPACES[@]}"; do
  kubectl create namespace "$ns" --dry-run=client -o yaml | kubectl apply -f -
  echo "  Created: ${ns}"
done

echo "=== Namespace setup complete ==="
kubectl get namespaces
