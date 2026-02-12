#!/bin/bash
# =============================================================================
# Full Reset — Tear down all workload namespaces, preserve cluster
# =============================================================================
set -euo pipefail

PRESERVE_CLUSTER=false
while [[ $# -gt 0 ]]; do
  case $1 in
    --preserve-cluster) PRESERVE_CLUSTER=true; shift ;;
    *) shift ;;
  esac
done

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

echo "=== Resetting experiment namespaces ==="
for ns in "${NAMESPACES[@]}"; do
  kubectl delete namespace "$ns" --ignore-not-found --wait=true --timeout=120s
  echo "  Deleted: ${ns}"
done

# Recreate empty namespaces
for ns in "${NAMESPACES[@]}"; do
  kubectl create namespace "$ns" --dry-run=client -o yaml | kubectl apply -f -
done

echo "=== Reset complete ==="
