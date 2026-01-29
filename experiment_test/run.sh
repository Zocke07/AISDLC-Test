#!/bin/bash
# ============================================
# ZT-AISDLC Experiment Prototype - Quick Start
# ============================================
# Run this script to set up and run the experiment

echo "============================================"
echo "ZT-AISDLC Experiment Prototype Setup"
echo "============================================"

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install pyyaml torch numpy tqdm --quiet

# Run experiment
echo ""
echo "============================================"
echo "Running Experiment"
echo "============================================"
python scripts/run_experiment.py "$@"

echo ""
echo "Experiment complete! Results saved in results/ directory."
