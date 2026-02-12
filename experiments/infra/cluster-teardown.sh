#!/bin/bash
# =============================================================================
# Cluster Teardown
# =============================================================================
set -euo pipefail

CLUSTER_NAME="${CLUSTER_NAME:-ztea-thesis}"

echo "=== Deleting kind cluster: ${CLUSTER_NAME} ==="
kind delete cluster --name "${CLUSTER_NAME}"
echo "=== Cluster deleted ==="
