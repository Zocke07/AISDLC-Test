#!/bin/bash
# =============================================================================
# NVIDIA GPU Device Plugin Setup
# =============================================================================
set -euo pipefail

echo "=== Installing NVIDIA device plugin ==="

# Install NVIDIA device plugin DaemonSet
kubectl apply -f https://raw.githubusercontent.com/NVIDIA/k8s-device-plugin/v0.14.1/nvidia-device-plugin.yml

# Wait for device plugin to be ready
echo "Waiting for NVIDIA device plugin..."
kubectl -n kube-system wait --for=condition=ready pod -l name=nvidia-device-plugin-ds --timeout=120s

# Verify GPU is schedulable
echo "=== GPU resources ==="
kubectl get nodes -o json | jq '.items[].status.capacity["nvidia.com/gpu"] // "none"'

echo "=== GPU plugin setup complete ==="
