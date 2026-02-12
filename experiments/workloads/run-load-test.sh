#!/bin/bash
# =============================================================================
# Load Test — Inference latency under load
# =============================================================================
set -euo pipefail

CONFIG="ztea"
RUNS=5
RPS=50
REQUESTS=1000

while [[ $# -gt 0 ]]; do
  case $1 in
    --config) CONFIG="$2"; shift 2 ;;
    --runs) RUNS="$2"; shift 2 ;;
    --rps) RPS="$2"; shift 2 ;;
    --requests) REQUESTS="$2"; shift 2 ;;
    *) shift ;;
  esac
done

NAMESPACE="edge-node-1"
if [[ "$CONFIG" == "traditional" ]]; then
  NAMESPACE="mlops-traditional"
fi

echo "=== Load test (config=${CONFIG}, rps=${RPS}, requests=${REQUESTS}, runs=${RUNS}) ==="

SVC_IP=$(kubectl get svc inference-server -n "${NAMESPACE}" -o jsonpath='{.spec.clusterIP}')

for i in $(seq 1 "$RUNS"); do
  echo "  Load test run ${i}/${RUNS}..."

  # Use vegeta for controlled load testing
  kubectl run loadtest-${i} --rm -i --restart=Never \
    -n "${NAMESPACE}" \
    --image=peterevans/vegeta:latest \
    -- sh -c "echo 'GET http://${SVC_IP}:8080/ping' | \
      vegeta attack -rate=${RPS}/s -duration=$((REQUESTS / RPS))s | \
      vegeta report -type=json"

  # 10s cooldown between runs
  sleep 10
done

echo "=== Load test complete ==="
