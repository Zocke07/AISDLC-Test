#!/bin/bash
# =============================================================================
# Collect Trust Metrics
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

echo "=== Collecting trust metrics (config=${CONFIG}) ==="

METRICS_FILE="${OUTPUT_DIR}/trust-metrics-${CONFIG}.json"

# TRUST-01: Trust boundary violations
BOUNDARY_VIOLATIONS=$(kubectl logs -n kube-system -l k8s-app=hubble --tail=5000 2>/dev/null | \
  grep "DROPPED" | grep -c "cross-namespace" 2>/dev/null || echo "0")

# TRUST-02: Identity verification failures
SPIRE_FAILURES=$(kubectl logs -n spire-system -l app=spire-server --tail=5000 2>/dev/null | \
  grep -c "attestation failed\|validation error" 2>/dev/null || echo "0")

API_AUTH_FAILURES=$(kubectl get events -A --field-selector reason=Forbidden 2>/dev/null | \
  wc -l 2>/dev/null || echo "0")

# TRUST-03: Audit log completeness
EXPECTED_ACTIONS=0
LOGGED_ACTIONS=0
# This would be computed from the known experiment action list vs audit log

# TRUST-04: Certificate rotation (SPIRE specific)
CERT_ROTATIONS=$(kubectl logs -n spire-system -l app=spire-agent --tail=5000 2>/dev/null | \
  grep -c "SVID updated\|SVID rotated" 2>/dev/null || echo "0")
ROTATION_FAILURES=$(kubectl logs -n spire-system -l app=spire-agent --tail=5000 2>/dev/null | \
  grep -c "rotation failed\|SVID error" 2>/dev/null || echo "0")

cat > "${METRICS_FILE}" <<EOF
{
  "config": "${CONFIG}",
  "timestamp": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "trust_boundary_violations": ${BOUNDARY_VIOLATIONS},
  "spire_attestation_failures": ${SPIRE_FAILURES},
  "api_auth_failures": ${API_AUTH_FAILURES},
  "audit_log_completeness": {
    "expected_actions": ${EXPECTED_ACTIONS},
    "logged_actions": ${LOGGED_ACTIONS},
    "completeness_pct": 0
  },
  "certificate_rotation": {
    "successful_rotations": ${CERT_ROTATIONS},
    "failed_rotations": ${ROTATION_FAILURES}
  }
}
EOF

echo "Trust metrics saved to ${METRICS_FILE}"
