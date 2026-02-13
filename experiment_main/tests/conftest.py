"""Pytest configuration for ZT-AISDLC test suite."""

import sys
from pathlib import Path

# Ensure experiment_main is on the path so imports resolve
sys.path.insert(0, str(Path(__file__).parent.parent))
sys.path.insert(0, str(Path(__file__).parent.parent / "infrastructure" / "gateway"))
