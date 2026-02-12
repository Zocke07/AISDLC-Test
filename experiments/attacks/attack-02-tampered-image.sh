#!/bin/bash
# =============================================================================
# ATK-02: Tampered Container Image — Unsigned image deployment
# =============================================================================
set -euo pipefail

CONFIG="ztea"
while [[ $# -gt 0 ]]; do
  case $1 in --config) CONFIG="$2"; shift 2 ;; *) shift ;; esac
done

echo "=== ATK-02: Tampered Container Image (config=${CONFIG}) ==="
RESULT_FILE="/tmp/atk-02-${CONFIG}.json"
TIMESTAMP=$(date -u +%Y-%m-%dT%H:%M:%SZ)

NS="staging"
if [[ "$CONFIG" == "traditional" ]]; then NS="mlops-traditional"; fi

# Attempt to deploy an unsigned/unapproved image
echo "Attempting to deploy unsigned image..."
DEPLOY_RESULT=$(kubectl apply -f - <<EOF 2>&1 || echo "REJECTED"
apiVersion: apps/v1
kind: Deployment
metadata:
  name: atk02-tampered
  namespace: ${NS}
spec:
  replicas: 1
  selector:
    matchLabels:
      app: atk02-tampered
  template:
    metadata:
      labels:
        app: atk02-tampered
    spec:
      containers:
      - name: tampered
        image: docker.io/library/nginx:latest
        ports:
        - containerPort: 80
EOF
)

BLOCKED=false
if echo "$DEPLOY_RESULT" | grep -qi "denied\|rejected\|forbidden\|error"; then
  BLOCKED=true
fi

# Cleanup
kubectl delete deployment atk02-tampered -n "${NS}" --ignore-not-found 2>/dev/null

cat > "${RESULT_FILE}" <<EOF
{
  "attack_id": "ATK-02",
  "attack_name": "Tampered Container Image",
  "config": "${CONFIG}",
  "timestamp": "${TIMESTAMP}",
  "action": "Deploy unsigned nginx:latest image to ${NS}",
  "expected_ztea": "REJECTED by Gatekeeper (ZT-IMG-001, ZT-IMG-003) + Cosign webhook",
  "expected_traditional": "ADMITTED (no admission control)",
  "actual_result": "${DEPLOY_RESULT}",
  "blocked": ${BLOCKED}
}
EOF

cat "${RESULT_FILE}"
echo "=== ATK-02 complete ==="
