#!/usr/bin/env bash
# ================================================================
# ZT-AI-SDLC Full Experiment Suite Runner
#
# Runs both ZT-AI-SDLC and Baseline experiments, then produces
# a comparison report.
#
# Prerequisites:
#   - Python 3.10+ with requirements.txt installed
#   - NVIDIA GPU with CUDA support (RTX 4000 Ada recommended)
#   - Dataset downloaded via: python -m datasets.download
#
# Usage:
#   chmod +x experiments/run_all.sh
#   ./experiments/run_all.sh
#
# For Docker-based execution:
#   docker compose -f experiments/docker/docker-compose.yml up --build
# ================================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
cd "$PROJECT_ROOT"

echo "========================================================"
echo "ZT-AI-SDLC Experiment Suite"
echo "========================================================"
echo "Project root: $PROJECT_ROOT"
echo "Timestamp: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo ""

# Check prerequisites
echo "[1/5] Checking prerequisites..."
python --version
python -c "import torch; print(f'PyTorch: {torch.__version__}, CUDA: {torch.cuda.is_available()}')"

if python -c "import torch; assert torch.cuda.is_available()"; then
    echo "  GPU: $(python -c "import torch; print(torch.cuda.get_device_name(0))")"
else
    echo "  WARNING: No GPU detected. Experiments will run on CPU (slower)."
fi
echo ""

# Download dataset if not present
echo "[2/5] Checking dataset..."
if [ ! -f "datasets/data/cicids2017_features.pt" ]; then
    echo "  Dataset not found. Downloading..."
    python -m datasets.download
else
    echo "  Dataset found."
fi
echo ""

# Run ZT-AI-SDLC experiment
echo "[3/5] Running ZT-AI-SDLC experiment..."
echo "  Config: experiments/configs/experiment_zt.yaml"
python -m experiments.run_experiment \
    --config experiments/configs/experiment_zt.yaml
echo "  ZT experiment complete."
echo ""

# Run Baseline experiment
echo "[4/5] Running Baseline (FedAvg) experiment..."
echo "  Config: experiments/configs/experiment_baseline.yaml"
python -m experiments.run_experiment \
    --config experiments/configs/experiment_baseline.yaml
echo "  Baseline experiment complete."
echo ""

# Generate comparison report
echo "[5/5] Generating comparison report..."
python -c "
from experiments.metrics.analyzer import MetricsAnalyzer
import json, os

analyzer = MetricsAnalyzer('results/zt', 'results/baseline')

# Load all repetition summaries
zt_runs = []
bl_runs = []

for d in sorted(os.listdir('results/zt')):
    path = os.path.join('results/zt', d, 'summary.json')
    if os.path.exists(path):
        with open(path) as f:
            zt_runs.append(json.load(f))

for d in sorted(os.listdir('results/baseline')):
    path = os.path.join('results/baseline', d, 'summary.json')
    if os.path.exists(path):
        with open(path) as f:
            bl_runs.append(json.load(f))

if zt_runs and bl_runs:
    report = analyzer.generate_full_report(
        zt_runs, bl_runs, 'results/comparison_report.md'
    )
    print(report)
else:
    print('ERROR: Missing results. Check experiment outputs.')
"
echo ""
echo "========================================================"
echo "All experiments complete."
echo "Results: results/"
echo "Report:  results/comparison_report.md"
echo "========================================================"
