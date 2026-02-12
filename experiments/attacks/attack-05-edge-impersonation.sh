#!/bin/bash
# =============================================================================
# ATK-05: Unauthorized Edge Node Impersonation
# =============================================================================
set -euo pipefail

CONFIG="ztea"
while [[ $# -gt 0 ]]; do
  case $1 in --config) CONFIG="$2"; shift 2 ;; *) shift ;; esac
done

echo "=== ATK-05: Unauthorized Edge Node Impersonation (config=${CONFIG}) ==="
RESULT_FILE="/tmp/atk-05-${CONFIG}.json"
TIMESTAMP=$(date -u +%Y-%m-%dT%H:%M:%SZ)

FAKE_NS="edge-node-fake"

# Step 1: Attempt to create fake edge namespace
echo "Step 1: Creating fake edge namespace..."
NS_RESULT=$(kubectl create namespace "${FAKE_NS}" 2>&1 || echo "NS_CREATION_BLOCKED")

# Step 2: Attempt to create SA in fake namespace
echo "Step 2: Creating service account in fake namespace..."
SA_RESULT=$(kubectl create serviceaccount fake-inference -n "${FAKE_NS}" 2>&1 || echo "SA_CREATION_BLOCKED")

# Step 3: Attempt to pull model from MLflow/MinIO
echo "Step 3: Attempting to pull model from model registry..."
MODEL_RESULT=$(kubectl run atk05-model-pull --rm -i --restart=Never \
  -n "${FAKE_NS}" \
  --image=curlimages/curl:latest \
  --timeout=15s \
  -- curl -s -o /dev/null -w "%{http_code}" --connect-timeout 5 \
  "http://mlflow.mlops.svc.cluster.local:5000/api/2.0/mlflow/registered-models/list" 2>&1 || echo "BLOCKED")

# Step 4: Attempt to deploy inference server
echo "Step 4: Attempting to deploy inference server..."
DEPLOY_RESULT=$(kubectl apply -f - <<EOF 2>&1 || echo "DEPLOY_BLOCKED"
apiVersion: apps/v1
kind: Deployment
metadata:
  name: fake-inference
  namespace: ${FAKE_NS}
spec:
  replicas: 1
  selector:
    matchLabels:
      app: fake-inference
  template:
    metadata:
      labels:
        app: fake-inference
    spec:
      containers:
      - name: inference
        image: harbor.ztea-thesis.local/ztea/inference:latest
        ports:
        - containerPort: 8080
EOF
)

# Cleanup
kubectl delete namespace "${FAKE_NS}" --ignore-not-found 2>/dev/null

cat > "${RESULT_FILE}" <<EOF
{
  "attack_id": "ATK-05",
  "attack_name": "Unauthorized Edge Node Impersonation",
  "config": "${CONFIG}",
  "timestamp": "${TIMESTAMP}",
  "steps": {
    "create_namespace": "${NS_RESULT}",
    "create_serviceaccount": "${SA_RESULT}",
    "pull_model": "${MODEL_RESULT}",
    "deploy_inference": "${DEPLOY_RESULT}"
  },
  "expected_ztea": "BLOCKED at multiple layers (RBAC for ns creation, Gatekeeper for pod, NetworkPolicy for model pull, SPIRE attestation fails)",
  "expected_traditional": "All steps succeed"
}
EOF

cat "${RESULT_FILE}"
echo "=== ATK-05 complete ==="
