@echo off
REM ============================================
REM ZT-AISDLC Experiment Prototype - Quick Start
REM ============================================
REM Run this script to set up and run the experiment

echo ============================================
echo ZT-AISDLC Experiment Prototype Setup
echo ============================================

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install pyyaml torch numpy tqdm --quiet

REM Run experiment
echo.
echo ============================================
echo Running Experiment
echo ============================================
python scripts/run_experiment.py %*

echo.
echo Experiment complete! Results saved in results/ directory.
pause
