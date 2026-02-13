#!/usr/bin/env python3
"""
Experimental Results Validation Script
======================================
Validates that summary statistics match calculations from raw data.

This script ensures reproducibility by verifying:
1. Raw data sample sizes match configuration
2. Aggregated statistics are correctly calculated from raw data
3. All expected files are present
4. Metadata is complete and consistent

Usage:
    python scripts/validate_results.py results/run_YYYYMMDD_HHMMSS/
    python scripts/validate_results.py --latest
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List, Any, Tuple
import statistics

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent.parent))


class ResultValidator:
    """Validates experimental results for thesis submission."""
    
    def __init__(self, run_dir: Path):
        self.run_dir = Path(run_dir)
        self.errors = []
        self.warnings = []
        self.passed = []
        
        if not self.run_dir.exists():
            raise ValueError(f"Run directory does not exist: {run_dir}")
    
    def validate_all(self) -> bool:
        """Run all validation checks."""
        print(f"\n{'='*70}")
        print(f"VALIDATING EXPERIMENTAL RUN: {self.run_dir.name}")
        print(f"{'='*70}\n")
        
        # Check file structure
        self._check_file_structure()
        
        # Validate metadata
        self._validate_metadata()
        
        # Validate each experiment
        for exp_name in ["experiment_a", "experiment_b", "experiment_c"]:
            self._validate_experiment(exp_name)
        
        # Print summary
        self._print_summary()
        
        return len(self.errors) == 0
    
    def _check_file_structure(self):
        """Verify expected directory structure exists."""
        print("📁 Checking file structure...")
        
        required_dirs = ["raw", "summary", "logs"]
        required_files = ["metadata.json", "RUN_SUMMARY.md"]
        
        for dirname in required_dirs:
            dir_path = self.run_dir / dirname
            if dir_path.exists():
                self.passed.append(f"Directory exists: {dirname}/")
            else:
                self.errors.append(f"Missing directory: {dirname}/")
        
        for filename in required_files:
            file_path = self.run_dir / filename
            if file_path.exists():
                self.passed.append(f"File exists: {filename}")
            else:
                self.errors.append(f"Missing file: {filename}")
        
        print(f"  ✓ Structure check complete\n")
    
    def _validate_metadata(self):
        """Validate metadata.json."""
        print("📋 Validating metadata...")
        
        metadata_file = self.run_dir / "metadata.json"
        if not metadata_file.exists():
            self.errors.append("metadata.json not found")
            return
        
        with open(metadata_file) as f:
            metadata = json.load(f)
        
        required_keys = ["run_timestamp", "run_date", "environment", "git"]
        for key in required_keys:
            if key in metadata:
                self.passed.append(f"Metadata contains: {key}")
            else:
                self.errors.append(f"Metadata missing: {key}")
        
        # Check git info
        git_info = metadata.get("git", {})
        if git_info.get("commit_hash") and git_info.get("commit_hash") != "unknown":
            self.passed.append(f"Git commit: {git_info['commit_hash'][:8]}...")
        else:
            self.warnings.append("Git commit hash not available")
        
        if git_info.get("has_uncommitted_changes"):
            self.warnings.append("Experiment run with uncommitted changes")
        else:
            self.passed.append("Clean git working tree")
        
        print(f"  ✓ Metadata validation complete\n")
    
    def _validate_experiment(self, exp_name: str):
        """Validate a single experiment's data."""
        print(f"🔬 Validating {exp_name}...")
        
        raw_file = self.run_dir / "raw" / f"{exp_name}_raw.json"
        summary_file = self.run_dir / "summary" / f"{exp_name}_summary.json"
        
        # Check files exist
        if not raw_file.exists():
            self.errors.append(f"{exp_name}: raw data file not found")
            return
        if not summary_file.exists():
            self.errors.append(f"{exp_name}: summary file not found")
            return
        
        # Load data
        with open(raw_file) as f:
            raw_data = json.load(f)
        with open(summary_file) as f:
            summary = json.load(f)
        
        # Validate traceability
        if '_traceability' in summary:
            trace = summary['_traceability']
            expected_raw = trace.get('raw_data_file', '')
            if f"{exp_name}_raw.json" in expected_raw:
                self.passed.append(f"{exp_name}: Traceability link valid")
            else:
                self.warnings.append(f"{exp_name}: Traceability link unclear")
        else:
            self.warnings.append(f"{exp_name}: No traceability metadata")
        
        # Validate sample sizes
        config_count = summary.get('total_measurements', 0)
        actual_count = len(raw_data)
        
        if config_count == actual_count:
            self.passed.append(f"{exp_name}: Sample size matches ({actual_count} records)")
        else:
            self.errors.append(f"{exp_name}: Sample size mismatch - expected {config_count}, got {actual_count}")
        
        # Validate statistics based on experiment type
        if exp_name == "experiment_a":
            self._validate_experiment_a_stats(raw_data, summary)
        elif exp_name == "experiment_b":
            self._validate_experiment_b_stats(raw_data, summary)
        elif exp_name == "experiment_c":
            self._validate_experiment_c_stats(raw_data, summary)
        
        print(f"  ✓ {exp_name} validation complete\n")
    
    def _validate_experiment_a_stats(self, raw_data: List[Dict], summary: Dict):
        """Validate Experiment A (Performance) statistics."""
        framework_stats = summary.get('framework_stats', {})
        
        for framework_name, stats in framework_stats.items():
            # Extract latencies for this framework from raw data
            framework_records = [r for r in raw_data if r.get('framework') == framework_name]
            
            if not framework_records:
                self.warnings.append(f"A/{framework_name}: No raw data found")
                continue
            
            latencies = [r.get('total_latency_ms', 0) for r in framework_records if r.get('success', True)]
            
            if not latencies:
                continue
            
            # Verify count
            expected_count = stats.get('count', 0)
            actual_count = len(latencies)
            if expected_count == actual_count:
                self.passed.append(f"A/{framework_name}: Count correct ({actual_count})")
            else:
                self.errors.append(f"A/{framework_name}: Count mismatch - {expected_count} vs {actual_count}")
            
            # Verify mean
            expected_mean = stats.get('mean_ms', 0)
            actual_mean = statistics.mean(latencies)
            if abs(expected_mean - actual_mean) < 0.01:
                self.passed.append(f"A/{framework_name}: Mean correct ({expected_mean:.2f}ms)")
            else:
                self.errors.append(f"A/{framework_name}: Mean mismatch - {expected_mean:.2f} vs {actual_mean:.2f}")
            
            # Verify std dev
            if len(latencies) > 1:
                expected_std = stats.get('std_ms', 0)
                actual_std = statistics.stdev(latencies)
                if abs(expected_std - actual_std) < 0.01:
                    self.passed.append(f"A/{framework_name}: Std dev correct")
                else:
                    self.errors.append(f"A/{framework_name}: Std dev mismatch - {expected_std:.2f} vs {actual_std:.2f}")
    
    def _validate_experiment_b_stats(self, raw_data: List[Dict], summary: Dict):
        """Validate Experiment B (Integrity) statistics."""
        framework_stats = summary.get('framework_stats', {})
        
        for framework_name, stats in framework_stats.items():
            framework_records = [r for r in raw_data if r.get('framework') == framework_name]
            
            if not framework_records:
                self.warnings.append(f"B/{framework_name}: No raw data found")
                continue
            
            # Calculate confusion matrix from raw data
            tp = sum(1 for r in framework_records 
                    if r.get('expected_tampered') and r.get('detected_tampered'))
            tn = sum(1 for r in framework_records 
                    if not r.get('expected_tampered') and not r.get('detected_tampered'))
            fp = sum(1 for r in framework_records 
                    if not r.get('expected_tampered') and r.get('detected_tampered'))
            fn = sum(1 for r in framework_records 
                    if r.get('expected_tampered') and not r.get('detected_tampered'))
            
            # Verify confusion matrix
            expected_tp = stats.get('true_positives', 0)
            expected_tn = stats.get('true_negatives', 0)
            expected_fp = stats.get('false_positives', 0)
            expected_fn = stats.get('false_negatives', 0)
            
            if (tp == expected_tp and tn == expected_tn and 
                fp == expected_fp and fn == expected_fn):
                self.passed.append(f"B/{framework_name}: Confusion matrix correct (TP={tp}, TN={tn}, FP={fp}, FN={fn})")
            else:
                self.errors.append(f"B/{framework_name}: Confusion matrix mismatch")
                self.errors.append(f"  Expected: TP={expected_tp}, TN={expected_tn}, FP={expected_fp}, FN={expected_fn}")
                self.errors.append(f"  Actual:   TP={tp}, TN={tn}, FP={fp}, FN={fn}")
            
            # Verify accuracy
            total = len(framework_records)
            correct = tp + tn
            expected_accuracy = stats.get('accuracy', 0)
            actual_accuracy = (correct / total * 100) if total > 0 else 0
            
            if abs(expected_accuracy - actual_accuracy) < 0.1:
                self.passed.append(f"B/{framework_name}: Accuracy correct ({expected_accuracy:.1f}%)")
            else:
                self.errors.append(f"B/{framework_name}: Accuracy mismatch - {expected_accuracy:.1f}% vs {actual_accuracy:.1f}%")
    
    def _validate_experiment_c_stats(self, raw_data: List[Dict], summary: Dict):
        """Validate Experiment C (Threat Detection) statistics."""
        framework_stats = summary.get('framework_stats', {})
        
        for framework_name, stats in framework_stats.items():
            framework_records = [r for r in raw_data if r.get('framework') == framework_name]
            
            if not framework_records:
                self.warnings.append(f"C/{framework_name}: No raw data found")
                continue
            
            # Calculate metrics from raw data
            correct = sum(1 for r in framework_records if r.get('correct', False))
            total = len(framework_records)
            
            expected_accuracy = stats.get('accuracy', 0)
            actual_accuracy = (correct / total * 100) if total > 0 else 0
            
            if abs(expected_accuracy - actual_accuracy) < 0.1:
                self.passed.append(f"C/{framework_name}: Accuracy correct ({expected_accuracy:.1f}%)")
            else:
                self.errors.append(f"C/{framework_name}: Accuracy mismatch - {expected_accuracy:.1f}% vs {actual_accuracy:.1f}%")
            
            # Verify confusion matrix
            tp = sum(1 for r in framework_records 
                    if r.get('expected_blocked') and r.get('actually_blocked'))
            tn = sum(1 for r in framework_records 
                    if not r.get('expected_blocked') and not r.get('actually_blocked'))
            fp = sum(1 for r in framework_records 
                    if not r.get('expected_blocked') and r.get('actually_blocked'))
            fn = sum(1 for r in framework_records 
                    if r.get('expected_blocked') and not r.get('actually_blocked'))
            
            expected_tp = stats.get('true_positives', 0)
            if tp == expected_tp:
                self.passed.append(f"C/{framework_name}: True positives correct ({tp})")
            else:
                self.errors.append(f"C/{framework_name}: True positives mismatch - {expected_tp} vs {tp}")
    
    def _print_summary(self):
        """Print validation summary."""
        print(f"\n{'='*70}")
        print("VALIDATION SUMMARY")
        print(f"{'='*70}\n")
        
        if self.passed:
            print(f"✅ PASSED ({len(self.passed)}):")
            for item in self.passed[:10]:  # Show first 10
                print(f"  ✓ {item}")
            if len(self.passed) > 10:
                print(f"  ... and {len(self.passed) - 10} more")
        
        if self.warnings:
            print(f"\n⚠️  WARNINGS ({len(self.warnings)}):")
            for item in self.warnings:
                print(f"  ⚠ {item}")
        
        if self.errors:
            print(f"\n❌ ERRORS ({len(self.errors)}):")
            for item in self.errors:
                print(f"  ✗ {item}")
        
        print(f"\n{'='*70}")
        if self.errors:
            print("❌ VALIDATION FAILED - ERRORS FOUND")
            print("   Please review errors above and regenerate data if needed.")
        else:
            print("✅ VALIDATION PASSED - ALL CHECKS SUCCESSFUL")
            print("   Results are ready for thesis submission.")
        print(f"{'='*70}\n")


def find_latest_run(base_dir: Path) -> Path:
    """Find the most recent experimental run."""
    run_dirs = sorted([d for d in base_dir.glob("run_*") if d.is_dir()], reverse=True)
    if not run_dirs:
        raise ValueError(f"No experimental runs found in {base_dir}")
    return run_dirs[0]


def main():
    parser = argparse.ArgumentParser(description="Validate experimental results")
    parser.add_argument("run_dir", nargs="?", help="Path to experimental run directory")
    parser.add_argument("--latest", action="store_true", help="Validate latest run")
    
    args = parser.parse_args()
    
    if args.latest:
        base_dir = Path(__file__).parent.parent / "results"
        run_dir = find_latest_run(base_dir)
        print(f"Validating latest run: {run_dir}")
    elif args.run_dir:
        run_dir = Path(args.run_dir)
    else:
        print("Error: Specify run directory or use --latest")
        parser.print_help()
        sys.exit(1)
    
    validator = ResultValidator(run_dir)
    success = validator.validate_all()
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
