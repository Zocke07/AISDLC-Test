#!/bin/bash
# =============================================================================
# Cluster Setup — kind cluster with GPU passthrough
# =============================================================================
set -euo pipefail

CLUSTER_NAME="${CLUSTER_NAME:-ztea-thesis}"
K8S_VERSION="${K8S_VERSION:-v1.28.0}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
K8S_DIR="${SCRIPT_DIR}/../../k8s"

echo "=== Creating kind cluster: ${CLUSTER_NAME} ==="

# Check prerequisites
for cmd in kind kubectl helm docker; do
  if ! command -v "$cmd" &> /dev/null; then
    echo "ERROR: ${cmd} is required but not installed."
    exit 1
  fi
done

# Check NVIDIA runtime
if ! docker info 2>/dev/null | grep -q "nvidia"; then
  echo "WARNING: NVIDIA container runtime not detected. GPU workloads may fail."
fi

# Create kind cluster with audit logging and GPU support
cat <<EOF | kind create cluster --name "${CLUSTER_NAME}" --image "kindest/node:${K8S_VERSION}" --config=-
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
nodes:
- role: control-plane
  kubeadmConfigPatches:
  - |
    kind: ClusterConfiguration
    apiServer:
      extraArgs:
        audit-policy-file: /etc/kubernetes/audit-policy.yaml
        audit-log-path: /var/log/kubernetes/audit.log
        audit-log-maxage: "7"
        audit-log-maxbackup: "3"
        audit-log-maxsize: "100"
      extraVolumes:
      - name: audit-policy
        hostPath: /etc/kubernetes/audit-policy.yaml
        mountPath: /etc/kubernetes/audit-policy.yaml
        readOnly: true
      - name: audit-log
        hostPath: /var/log/kubernetes
        mountPath: /var/log/kubernetes
  extraMounts:
  - hostPath: /dev/nvidia0
    containerPath: /dev/nvidia0
  - hostPath: /dev/nvidiactl
    containerPath: /dev/nvidiactl
  - hostPath: /dev/nvidia-uvm
    containerPath: /dev/nvidia-uvm
EOF

echo "=== Cluster ${CLUSTER_NAME} created ==="

# Apply audit policy
kubectl apply -f "${K8S_DIR}/base/audit-policy.yaml" 2>/dev/null || true

# Create namespaces
"${SCRIPT_DIR}/namespace-setup.sh"

echo "=== Cluster setup complete ==="
kubectl cluster-info --context "kind-${CLUSTER_NAME}"
