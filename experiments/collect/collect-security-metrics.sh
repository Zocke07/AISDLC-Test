#!/bin/bash
# =============================================================================
# Collect Security Metrics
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

echo "=== Collecting security metrics (config=${CONFIG}) ==="

METRICS_FILE="${OUTPUT_DIR}/security-metrics-${CONFIG}.json"

# Collect Gatekeeper audit results
echo "Collecting Gatekeeper audit..."
GATEKEEPER_VIOLATIONS=$(kubectl get constraints -A -o json 2>/dev/null | \
  jq '[.items[] | {name: .metadata.name, violations: (.status.totalViolations // 0)}]' 2>/dev/null || echo "[]")

# Collect NetworkPolicy deny events (from Hubble if available)
echo "Collecting network policy events..."
NETWORK_DENIES=$(kubectl logs -n kube-system -l k8s-app=hubble --tail=1000 2>/dev/null | \
  grep -c "DROPPED" 2>/dev/null || echo "0")

# Collect Falco alerts
echo "Collecting Falco alerts..."
FALCO_ALERTS=$(kubectl logs -n falco-system -l app.kubernetes.io/name=falco --tail=1000 2>/dev/null | \
  grep -c "Warning\|Error\|Critical" 2>/dev/null || echo "0")

# Collect K8s audit log summary
echo "Collecting audit log summary..."
AUDIT_ENTRIES=$(kubectl exec -n kube-system \
  $(kubectl get pods -n kube-system -l component=kube-apiserver -o jsonpath='{.items[0].metadata.name}' 2>/dev/null) \
  -- wc -l /var/log/kubernetes/audit.log 2>/dev/null || echo "0")

cat > "${METRICS_FILE}" <<EOF
{
  "config": "${CONFIG}",
  "timestamp": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "gatekeeper_violations": ${GATEKEEPER_VIOLATIONS},
  "network_policy_denies": ${NETWORK_DENIES},
  "falco_alerts": ${FALCO_ALERTS},
  "audit_log_entries": ${AUDIT_ENTRIES},
  "attack_results": $(cat /tmp/atk-*-${CONFIG}.json 2>/dev/null | jq -s '.' || echo "[]")
}
EOF

echo "Security metrics saved to ${METRICS_FILE}"
