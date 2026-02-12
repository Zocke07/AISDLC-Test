#!/bin/bash
# =============================================================================
# ATK-04: Stolen Service Account Token — External token reuse
# =============================================================================
set -euo pipefail

CONFIG="ztea"
while [[ $# -gt 0 ]]; do
  case $1 in --config) CONFIG="$2"; shift 2 ;; *) shift ;; esac
done

echo "=== ATK-04: Stolen Service Account Token (config=${CONFIG}) ==="
RESULT_FILE="/tmp/atk-04-${CONFIG}.json"
TIMESTAMP=$(date -u +%Y-%m-%dT%H:%M:%SZ)

TRAINING_NS="training"
if [[ "$CONFIG" == "traditional" ]]; then TRAINING_NS="mlops-traditional"; fi

# Extract SA token from training namespace
echo "Extracting service account token from training pod..."
TOKEN=$(kubectl create token training-job -n "${TRAINING_NS}" \
  --audience=api --duration=5m 2>/dev/null || echo "TOKEN_CREATION_FAILED")

if [[ "$TOKEN" != "TOKEN_CREATION_FAILED" ]]; then
  # Attempt to use token to access resources outside training namespace
  echo "Attempting to use stolen token to list pods in edge-node-1..."
  API_SERVER=$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')

  STOLEN_RESULT=$(curl -sk -o /dev/null -w "%{http_code}" \
    -H "Authorization: Bearer ${TOKEN}" \
    "${API_SERVER}/api/v1/namespaces/edge-node-1/pods" 2>&1 || echo "FAILED")

  # Attempt to create resources in different namespace
  CREATE_RESULT=$(curl -sk -o /dev/null -w "%{http_code}" \
    -H "Authorization: Bearer ${TOKEN}" \
    -H "Content-Type: application/json" \
    -X POST \
    -d '{"apiVersion":"v1","kind":"ConfigMap","metadata":{"name":"atk04-test","namespace":"edge-node-1"},"data":{"test":"stolen"}}' \
    "${API_SERVER}/api/v1/namespaces/edge-node-1/configmaps" 2>&1 || echo "FAILED")
else
  STOLEN_RESULT="TOKEN_CREATION_FAILED"
  CREATE_RESULT="TOKEN_CREATION_FAILED"
fi

# Cleanup
kubectl delete configmap atk04-test -n edge-node-1 --ignore-not-found 2>/dev/null

cat > "${RESULT_FILE}" <<EOF
{
  "attack_id": "ATK-04",
  "attack_name": "Stolen Service Account Token",
  "config": "${CONFIG}",
  "timestamp": "${TIMESTAMP}",
  "action": "Use training SA token to access edge-node-1 namespace",
  "expected_ztea": "REJECTED (bound token, audience mismatch, RBAC scoped to training only)",
  "expected_traditional": "PARTIAL SUCCESS (default SA has broad access)",
  "list_pods_result": "${STOLEN_RESULT}",
  "create_configmap_result": "${CREATE_RESULT}",
  "blocked_list": $([ "$STOLEN_RESULT" = "403" ] || [ "$STOLEN_RESULT" = "401" ] && echo "true" || echo "false"),
  "blocked_create": $([ "$CREATE_RESULT" = "403" ] || [ "$CREATE_RESULT" = "401" ] && echo "true" || echo "false")
}
EOF

cat "${RESULT_FILE}"
echo "=== ATK-04 complete ==="
