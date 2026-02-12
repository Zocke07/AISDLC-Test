#!/bin/bash
# =============================================================================
# Run Training Job
# =============================================================================
set -euo pipefail

CONFIG="${2:-ztea}"
RUNS="${4:-10}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
K8S_DIR="${SCRIPT_DIR}/../../k8s"

while [[ $# -gt 0 ]]; do
  case $1 in
    --config) CONFIG="$2"; shift 2 ;;
    --runs) RUNS="$2"; shift 2 ;;
    *) shift ;;
  esac
done

echo "=== Running training job (config=${CONFIG}, runs=${RUNS}) ==="

for i in $(seq 1 "$RUNS"); do
  echo "  Run ${i}/${RUNS}..."
  JOB_NAME="training-run-${i}-$(date +%s)"

  # Create job with unique name
  kubectl apply -f "${K8S_DIR}/base/training-job.yaml" \
    --dry-run=client -o json | \
    jq ".metadata.name = \"${JOB_NAME}\"" | \
    kubectl apply -f -

  # Wait for completion
  kubectl wait --for=condition=complete "job/${JOB_NAME}" \
    -n training --timeout=3600s

  # Extract timing
  START=$(kubectl get "job/${JOB_NAME}" -n training -o jsonpath='{.status.startTime}')
  END=$(kubectl get "job/${JOB_NAME}" -n training -o jsonpath='{.status.completionTime}')
  echo "    Start: ${START}, End: ${END}"

  # Cleanup job
  kubectl delete "job/${JOB_NAME}" -n training
done

echo "=== Training runs complete ==="
