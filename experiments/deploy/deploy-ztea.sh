#!/bin/bash
# =============================================================================
# Deploy ZTEA — Full Zero-Trust Enforcement Architecture
# =============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
K8S_DIR="${SCRIPT_DIR}/../../k8s"
POLICIES_DIR="${SCRIPT_DIR}/../../policies"

echo "=== Deploying ZTEA (Zero-Trust Enforcement Architecture) ==="

# 1. Create namespaces with PodSecurity labels
echo "[1/7] Creating namespaces with PodSecurity enforcement..."
kubectl apply -f "${K8S_DIR}/ztea/namespaces.yaml"

# 2. Apply RBAC (fine-grained per-SA per-namespace)
echo "[2/7] Applying RBAC policies..."
kubectl apply -f "${K8S_DIR}/ztea/rbac.yaml"

# 3. Apply NetworkPolicies (default-deny + explicit allow)
echo "[3/7] Applying NetworkPolicies..."
kubectl apply -f "${K8S_DIR}/ztea/network-policies.yaml"

# 4. Install and configure OPA Gatekeeper
echo "[4/7] Installing OPA Gatekeeper..."
helm repo add gatekeeper https://open-policy-agent.github.io/gatekeeper/charts --force-update
helm upgrade --install gatekeeper gatekeeper/gatekeeper \
  --namespace gatekeeper-system --create-namespace \
  --set auditInterval=30 \
  --wait

# Apply Gatekeeper policies
kubectl apply -f "${POLICIES_DIR}/gatekeeper-policies.yaml"

# 5. Install SPIRE (SPIFFE Runtime Environment)
echo "[5/7] Installing SPIRE..."
helm repo add spiffe https://spiffe.github.io/helm-charts-hardened --force-update
helm upgrade --install spire spiffe/spire \
  --namespace spire-system --create-namespace \
  --set spire-server.trustDomain=ztea-thesis.local \
  --wait

# 6. Install Falco for runtime monitoring
echo "[6/7] Installing Falco..."
helm repo add falcosecurity https://falcosecurity.github.io/charts --force-update
helm upgrade --install falco falcosecurity/falco \
  --namespace falco-system --create-namespace \
  --set driver.kind=ebpf \
  --wait

# 7. Deploy MLOps components
echo "[7/7] Deploying MLOps workloads..."
kubectl apply -f "${K8S_DIR}/base/training-job.yaml"
kubectl apply -f "${K8S_DIR}/base/inference-deployment.yaml"

echo "=== ZTEA deployment complete ==="
echo "Verifying deployment health..."
kubectl get pods --all-namespaces -l ztea.thesis/stage
