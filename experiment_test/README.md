# ZT-AISDLC Experiment Test Prototype

A lightweight prototype for testing the full ZT-AISDLC experiment pipeline on a personal laptop (NVIDIA RTX 4050).

## Purpose

This prototype validates the complete experimental workflow:
- **Data Loading** → Mock/synthetic vulnerability and code data
- **Model Setup** → Lightweight transformer or simulation
- **Training Loop** → Few epochs with small batches
- **Evaluation** → All three experiments (A, B, C)
- **Results Saving** → JSON/CSV outputs

## Project Structure

```
experiment_test/
├── configs/
│   └── config.yaml           # All configurable parameters
├── data/
│   ├── __init__.py
│   └── data_loader.py        # Synthetic/mock data generation
├── models/
│   ├── __init__.py
│   └── zt_model.py           # Lightweight model implementations
├── baselines/
│   ├── __init__.py
│   ├── nist_baseline.py      # NIST SSDF baseline
│   └── microsoft_baseline.py # Microsoft SDL baseline
├── experiments/
│   ├── __init__.py
│   ├── experiment_a.py       # Performance overhead test
│   ├── experiment_b.py       # Integrity verification test
│   └── experiment_c.py       # Threat detection test
├── scripts/
│   └── run_experiment.py     # Main entry point
├── results/                  # Output directory (created at runtime)
├── requirements.txt
└── README.md
```

## Quick Start

### 1. Setup Environment

```bash
# Create virtual environment
python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Activate (Linux/Mac)
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Experiment

```bash
# Run all experiments with default config
python scripts/run_experiment.py

# Run with custom config
python scripts/run_experiment.py --config configs/config.yaml

# Run specific experiment only
python scripts/run_experiment.py --experiment a
python scripts/run_experiment.py --experiment b
python scripts/run_experiment.py --experiment c

# Run with verbose output
python scripts/run_experiment.py --verbose
```

### 3. View Results

Results are saved in the `results/` directory:
- `experiment_a_results.json` - Performance metrics
- `experiment_b_results.json` - Integrity verification results
- `experiment_c_results.json` - Threat detection results
- `summary_report.json` - Combined summary

## Configuration

Edit `configs/config.yaml` to change parameters:

```yaml
# ============================================================
# LAPTOP SETTINGS (RTX 4050) - Current defaults
# ============================================================
data:
  num_samples: 100        # Small dataset for quick testing
  synthetic: true         # Use generated mock data

model:
  hidden_size: 128        # Reduced model size
  num_layers: 2           # Fewer layers
  use_gpu: auto           # Auto-detect CUDA

training:
  batch_size: 8           # Small batches for laptop GPU
  num_epochs: 3           # Few epochs for testing
  learning_rate: 0.001

# ============================================================
# LAB SETTINGS (RTX 4000 Ada) - Uncomment to scale up
# ============================================================
# data:
#   num_samples: 10000
#   synthetic: false
#   real_data_path: "../experiment/data/real_vuln_dataset.csv"
#
# model:
#   hidden_size: 768
#   num_layers: 12
#   use_gpu: true
#
# training:
#   batch_size: 32
#   num_epochs: 50
#   learning_rate: 0.0001
```

## Scaling to Lab Environment

When moving to the RTX 4000 Ada lab machine:

1. **Update config.yaml** - Uncomment the "LAB SETTINGS" section
2. **Increase data size** - Set `synthetic: false` and point to real data
3. **Scale model** - Increase `hidden_size` and `num_layers`
4. **Increase training** - More epochs and larger batches

No code changes needed - only configuration updates!

## GPU Usage

- GPU is **automatically detected** via CUDA
- Set `model.use_gpu: false` to force CPU mode
- Monitor GPU with: `nvidia-smi -l 1`

## Experiments Overview

### Experiment A: Performance Overhead (RQ2)
Measures latency overhead of ZT-AISDLC vs baselines.

### Experiment B: Artifact Integrity (RQ3)
Tests hash-chain verification for tampering detection.

### Experiment C: Threat Detection (RQ4)
Tests prompt injection and threat prevention.

## Requirements

- Python 3.9+
- PyTorch 2.0+ (with CUDA for GPU)
- NVIDIA GPU (optional, auto-detected)
- 8GB+ RAM recommended

## Troubleshooting

**CUDA out of memory:**
- Reduce `batch_size` in config
- Reduce `hidden_size` in config

**Slow performance:**
- Ensure GPU is detected (`use_gpu: auto`)
- Check with `python -c "import torch; print(torch.cuda.is_available())"`

**Missing dependencies:**
- Run `pip install -r requirements.txt`
