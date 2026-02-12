#!/bin/bash
# =============================================================================
# Run Inference Test
# =============================================================================
set -euo pipefail

CONFIG="ztea"
while [[ $# -gt 0 ]]; do
  case $1 in
    --config) CONFIG="$2"; shift 2 ;;
    *) shift ;;
  esac
done

echo "=== Running inference test (config=${CONFIG}) ==="

# Wait for inference server to be ready
NAMESPACE="edge-node-1"
if [[ "$CONFIG" == "traditional" ]]; then
  NAMESPACE="mlops-traditional"
fi

kubectl wait --for=condition=ready pod -l app=inference-server \
  -n "${NAMESPACE}" --timeout=300s

# Get service endpoint
SVC_IP=$(kubectl get svc inference-server -n "${NAMESPACE}" -o jsonpath='{.spec.clusterIP}')

# Run test inference via kubectl exec from a test pod
kubectl run inference-test --rm -i --restart=Never \
  -n "${NAMESPACE}" \
  --image=curlimages/curl:latest \
  -- curl -s -o /dev/null -w "%{http_code} %{time_total}" \
  "http://${SVC_IP}:8080/ping"

echo "=== Inference test complete ==="
