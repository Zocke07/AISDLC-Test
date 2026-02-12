#!/bin/bash
# =============================================================================
# Collect Performance Metrics
# =============================================================================
set -euo pipefail

CONFIG="ztea"
OUTPUT_DIR="."

while [[ $# -gt 0 ]]; do
  case $1 in
    --config) CONFIG="$2"; shift 2 ;;
    --output) OUTPUT_DIR="$2"; shift 2 ;;
    *) shift ;;
  esac
done

echo "=== Collecting performance metrics (config=${CONFIG}) ==="

METRICS_FILE="${OUTPUT_DIR}/performance-metrics-${CONFIG}.json"

# PERF-01: Deployment latency
echo "Collecting deployment latency..."
DEPLOY_LATENCIES=$(kubectl get pods -A -l ztea.thesis/stage -o json 2>/dev/null | \
  jq '[.items[] | {
    name: .metadata.name,
    namespace: .metadata.namespace,
    created: .metadata.creationTimestamp,
    ready: (.status.conditions[] | select(.type=="Ready") | .lastTransitionTime)
  }]' 2>/dev/null || echo "[]")

# PERF-02: Training job durations
echo "Collecting training job durations..."
TRAINING_DURATIONS=$(kubectl get jobs -n training -o json 2>/dev/null | \
  jq '[.items[] | {
    name: .metadata.name,
    start: .status.startTime,
    completion: .status.completionTime,
    succeeded: .status.succeeded
  }]' 2>/dev/null || echo "[]")

# PERF-04: Resource utilization (from Prometheus if available)
echo "Collecting resource utilization..."
PROMETHEUS_URL="http://prometheus.monitoring.svc.cluster.local:9090"
CPU_USAGE=$(curl -s "${PROMETHEUS_URL}/api/v1/query?query=sum(rate(container_cpu_usage_seconds_total[5m]))by(namespace)" 2>/dev/null || echo "null")
MEM_USAGE=$(curl -s "${PROMETHEUS_URL}/api/v1/query?query=sum(container_memory_working_set_bytes)by(namespace)" 2>/dev/null || echo "null")

cat > "${METRICS_FILE}" <<EOF
{
  "config": "${CONFIG}",
  "timestamp": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "deployment_latencies": ${DEPLOY_LATENCIES},
  "training_durations": ${TRAINING_DURATIONS},
  "cpu_usage_by_namespace": ${CPU_USAGE},
  "memory_usage_by_namespace": ${MEM_USAGE}
}
EOF

echo "Performance metrics saved to ${METRICS_FILE}"
