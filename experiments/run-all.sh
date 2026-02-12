#!/bin/bash
# =============================================================================
# ZTEA Experiment Orchestrator — Master Entry Point
# =============================================================================
# Executes all experiments across all three configurations:
#   1. Traditional MLOps (no security)
#   2. DevSecOps-style pipeline
#   3. ZTEA (Zero-Trust Enforcement Architecture)
#
# Usage: ./run-all.sh [--config <traditional|devsecops|ztea|all>] [--skip-infra]
# =============================================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
RESULTS_DIR="${SCRIPT_DIR}/../evaluation/results"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
RUN_DIR="${RESULTS_DIR}/run_${TIMESTAMP}"

CONFIGS=("traditional" "devsecops" "ztea")
SKIP_INFRA=false
SELECTED_CONFIG="all"

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --config) SELECTED_CONFIG="$2"; shift 2 ;;
    --skip-infra) SKIP_INFRA=true; shift ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

if [[ "$SELECTED_CONFIG" != "all" ]]; then
  CONFIGS=("$SELECTED_CONFIG")
fi

mkdir -p "$RUN_DIR"
echo "=== ZTEA Experiment Run: ${TIMESTAMP} ===" | tee "${RUN_DIR}/run.log"
echo "Configurations: ${CONFIGS[*]}" | tee -a "${RUN_DIR}/run.log"

# --- Infrastructure Setup ---
if [[ "$SKIP_INFRA" == "false" ]]; then
  echo "[1/5] Setting up cluster infrastructure..." | tee -a "${RUN_DIR}/run.log"
  "${SCRIPT_DIR}/infra/cluster-setup.sh" 2>&1 | tee -a "${RUN_DIR}/run.log"
  "${SCRIPT_DIR}/infra/gpu-plugin-setup.sh" 2>&1 | tee -a "${RUN_DIR}/run.log"
fi

# --- Per-Configuration Experiments ---
for config in "${CONFIGS[@]}"; do
  echo "=== Configuration: ${config} ===" | tee -a "${RUN_DIR}/run.log"
  CONFIG_DIR="${RUN_DIR}/${config}"
  mkdir -p "${CONFIG_DIR}"

  # Deploy
  echo "[2/5] Deploying ${config}..." | tee -a "${RUN_DIR}/run.log"
  "${SCRIPT_DIR}/deploy/deploy-${config}.sh" 2>&1 | tee -a "${CONFIG_DIR}/deploy.log"

  # Workloads
  echo "[3/5] Running workloads for ${config}..." | tee -a "${RUN_DIR}/run.log"
  "${SCRIPT_DIR}/workloads/run-training.sh" --config "${config}" --runs 10 2>&1 | tee -a "${CONFIG_DIR}/training.log"
  "${SCRIPT_DIR}/workloads/run-inference-test.sh" --config "${config}" 2>&1 | tee -a "${CONFIG_DIR}/inference.log"
  "${SCRIPT_DIR}/workloads/run-load-test.sh" --config "${config}" --runs 5 --rps 50 --requests 1000 2>&1 | tee -a "${CONFIG_DIR}/loadtest.log"

  # Attacks
  echo "[4/5] Executing attack scenarios for ${config}..." | tee -a "${RUN_DIR}/run.log"
  for attack_script in "${SCRIPT_DIR}"/attacks/attack-*.sh; do
    attack_name=$(basename "${attack_script}" .sh)
    echo "  Running ${attack_name}..." | tee -a "${RUN_DIR}/run.log"
    "${attack_script}" --config "${config}" 2>&1 | tee -a "${CONFIG_DIR}/${attack_name}.log"
  done

  # Collect Metrics
  echo "[5/5] Collecting metrics for ${config}..." | tee -a "${RUN_DIR}/run.log"
  "${SCRIPT_DIR}/collect/collect-security-metrics.sh" --config "${config}" --output "${CONFIG_DIR}" 2>&1 | tee -a "${CONFIG_DIR}/metrics.log"
  "${SCRIPT_DIR}/collect/collect-performance-metrics.sh" --config "${config}" --output "${CONFIG_DIR}" 2>&1 | tee -a "${CONFIG_DIR}/metrics.log"
  "${SCRIPT_DIR}/collect/collect-trust-metrics.sh" --config "${config}" --output "${CONFIG_DIR}" 2>&1 | tee -a "${CONFIG_DIR}/metrics.log"

  # Teardown (namespace-level, preserve cluster)
  "${SCRIPT_DIR}/teardown/full-reset.sh" --preserve-cluster 2>&1 | tee -a "${CONFIG_DIR}/teardown.log"
done

# --- Export Results ---
echo "=== Exporting results ===" | tee -a "${RUN_DIR}/run.log"
"${SCRIPT_DIR}/collect/export-results.sh" --input "${RUN_DIR}" --output "${RUN_DIR}/final" 2>&1 | tee -a "${RUN_DIR}/run.log"

# --- Cluster Teardown ---
if [[ "$SKIP_INFRA" == "false" ]]; then
  echo "=== Tearing down cluster ===" | tee -a "${RUN_DIR}/run.log"
  "${SCRIPT_DIR}/infra/cluster-teardown.sh" 2>&1 | tee -a "${RUN_DIR}/run.log"
fi

echo "=== Experiment run complete: ${RUN_DIR} ===" | tee -a "${RUN_DIR}/run.log"
