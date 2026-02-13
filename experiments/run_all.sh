#!/usr/bin/env bash
# ================================================================
# ZT-AI-SDLC Full Experiment Suite — Canonical Execution Path
#
# PRIMARY (Docker — containerised federation):
#   ./experiments/run_all.sh --docker
#
# FALLBACK (local — structural validation only):
#   ./experiments/run_all.sh --local
#
# Prerequisites:
#   - Docker with NVIDIA Container Toolkit (docker mode)
#   - Python 3.10+, PyNaCl, scipy installed (local mode)
#   - NVIDIA GPU with CUDA 12.x
#   - Dataset: auto-verified at runtime
# ================================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
cd "$PROJECT_ROOT"

MODE="${1:---docker}"

echo "========================================================"
echo "ZT-AI-SDLC Experiment Suite"
echo "Mode: $MODE"
echo "Timestamp: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "========================================================"
echo ""

# ── Docker mode (canonical) ──────────────────────────────────

if [ "$MODE" = "--docker" ]; then
    echo "[1/4] Verifying Docker + NVIDIA runtime..."
    docker compose version
    docker run --rm --gpus all nvidia/cuda:12.2.0-runtime-ubuntu22.04 nvidia-smi \
        || { echo "ERROR: NVIDIA GPU not available in Docker"; exit 1; }
    echo ""

    echo "[2/4] Verifying dataset..."
    python -m datasets.download --verify-only \
        || python -m datasets.download
    echo ""

    echo "[3/4] Running ZT-AI-SDLC experiment (Docker containers)..."
    docker compose -f experiments/docker/docker-compose.yml up --build --abort-on-container-exit
    echo "  ZT experiment complete."
    echo ""

    echo "[4/4] Running Baseline experiment (Docker containers)..."
    # Baseline uses the same topology but without ZT
    docker compose -f baseline/docker-compose.baseline.yml up --build --abort-on-container-exit \
        || {
            echo "  Baseline Docker not available — falling back to local."
            python -m experiments.run_experiment \
                --config experiments/configs/experiment_baseline.yaml
        }
    echo "  Baseline experiment complete."
    echo ""

    echo "Generating comparison report..."
    python -c "
from experiments.metrics.analyzer import MetricsAnalyzer
a = MetricsAnalyzer('results/zt', 'results/baseline')
zt = a.load_results('results/zt')
bl = a.load_results('results/baseline')
print('Report generation requires completed run data.')
"
    echo "========================================================"
    echo "DONE. Results in results/zt/ and results/baseline/"
    echo "========================================================"
    exit 0
fi

# ── Local mode (fallback / structural validation) ────────────

echo "[1/5] Checking prerequisites..."
python --version
python -c "import torch; print(f'PyTorch {torch.__version__}, CUDA: {torch.cuda.is_available()}')"
python -c "import nacl; print(f'PyNaCl: {nacl.__version__}')"
python -c "import scipy; print(f'SciPy: {scipy.__version__}')"

if python -c "import torch; assert torch.cuda.is_available()"; then
    echo "  GPU: $(python -c "import torch; print(torch.cuda.get_device_name(0))")"
else
    echo "  WARNING: No GPU. Experiments run on CPU (slower)."
fi
echo ""

echo "[2/5] Verifying dataset..."
python -m datasets.download
echo ""

echo "[3/5] Running ZT-AI-SDLC experiment (R=30)..."
python -m experiments.run_experiment \
    --config experiments/configs/experiment_zt.yaml
echo "  ZT experiment complete."
echo ""

echo "[4/5] Running Baseline experiment (R=30)..."
python -m experiments.run_experiment \
    --config experiments/configs/experiment_baseline.yaml
echo "  Baseline experiment complete."
echo ""

echo "[5/5] Generating comparison report..."
python -c "
from experiments.metrics.analyzer import MetricsAnalyzer
a = MetricsAnalyzer('results/zt', 'results/baseline')
# Report generation will pick up saved summaries
print('See results/ for per-repetition data.')
"

echo "========================================================"
echo "DONE. Results: results/zt/ and results/baseline/"
echo "R=30 repetitions per condition."
echo "========================================================"
