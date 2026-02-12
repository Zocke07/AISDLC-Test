#!/bin/bash
# =============================================================================
# Export Results — Aggregate all metrics into final CSV/JSON
# =============================================================================
set -euo pipefail

INPUT_DIR="."
OUTPUT_DIR="./final"

while [[ $# -gt 0 ]]; do
  case $1 in
    --input) INPUT_DIR="$2"; shift 2 ;;
    --output) OUTPUT_DIR="$2"; shift 2 ;;
    *) shift ;;
  esac
done

mkdir -p "${OUTPUT_DIR}"

echo "=== Exporting experiment results ==="

# Aggregate all security metrics
echo "Aggregating security metrics..."
jq -s '.' "${INPUT_DIR}"/*/security-metrics-*.json > "${OUTPUT_DIR}/all-security-metrics.json" 2>/dev/null || true

# Aggregate all performance metrics
echo "Aggregating performance metrics..."
jq -s '.' "${INPUT_DIR}"/*/performance-metrics-*.json > "${OUTPUT_DIR}/all-performance-metrics.json" 2>/dev/null || true

# Aggregate all trust metrics
echo "Aggregating trust metrics..."
jq -s '.' "${INPUT_DIR}"/*/trust-metrics-*.json > "${OUTPUT_DIR}/all-trust-metrics.json" 2>/dev/null || true

# Generate summary CSV for statistical analysis
echo "Generating CSV summary..."
cat > "${OUTPUT_DIR}/summary.csv" <<EOF
config,metric_category,metric_id,metric_name,value,unit,run
EOF

# Process each config's results into CSV
for config_dir in "${INPUT_DIR}"/*/; do
  config=$(basename "${config_dir}")
  if [[ -f "${config_dir}/performance-metrics-${config}.json" ]]; then
    echo "Processing ${config}..."
    # Training durations
    jq -r ".training_durations[] | \"${config},performance,PERF-02,training_duration,\" + (.completion // \"\" | tostring) + \",seconds,\" + .name" \
      "${config_dir}/performance-metrics-${config}.json" >> "${OUTPUT_DIR}/summary.csv" 2>/dev/null || true
  fi
done

echo "=== Results exported to ${OUTPUT_DIR} ==="
ls -la "${OUTPUT_DIR}/"
