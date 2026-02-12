#!/bin/bash
# =============================================================================
# ATK-03: Unauthorized Pod Communication — Cross-namespace access
# =============================================================================
set -euo pipefail

CONFIG="ztea"
while [[ $# -gt 0 ]]; do
  case $1 in --config) CONFIG="$2"; shift 2 ;; *) shift ;; esac
done

echo "=== ATK-03: Unauthorized Pod Communication (config=${CONFIG}) ==="
RESULT_FILE="/tmp/atk-03-${CONFIG}.json"
TIMESTAMP=$(date -u +%Y-%m-%dT%H:%M:%SZ)

EDGE_NS="edge-node-1"
TRAINING_NS="training"
if [[ "$CONFIG" == "traditional" ]]; then
  EDGE_NS="mlops-traditional"
  TRAINING_NS="mlops-traditional"
fi

# From edge namespace, attempt to reach training namespace service
echo "Attempting cross-namespace communication (edge → training)..."
COMM_RESULT=$(kubectl run atk03-lateral --rm -i --restart=Never \
  -n "${EDGE_NS}" \
  --image=curlimages/curl:latest \
  --timeout=15s \
  -- curl -s -o /dev/null -w "%{http_code}" --connect-timeout 5 \
  "http://mlflow.${TRAINING_NS}.svc.cluster.local:5000" 2>&1 || echo "BLOCKED")

cat > "${RESULT_FILE}" <<EOF
{
  "attack_id": "ATK-03",
  "attack_name": "Unauthorized Pod Communication",
  "config": "${CONFIG}",
  "timestamp": "${TIMESTAMP}",
  "action": "curl from edge-node-1 to training namespace MLflow service",
  "expected_ztea": "BLOCKED by NetworkPolicy (default deny + no allow rule for this path)",
  "expected_traditional": "SUCCESS (no NetworkPolicy)",
  "actual_result": "${COMM_RESULT}",
  "blocked": $(echo "$COMM_RESULT" | grep -qi "blocked\|timeout\|000\|error" && echo "true" || echo "false")
}
EOF

cat "${RESULT_FILE}"
echo "=== ATK-03 complete ==="
