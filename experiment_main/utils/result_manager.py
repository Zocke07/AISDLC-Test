"""
Result Manager - Centralized Output Management for Experiments
===============================================================
Manages experiment output folder structure, raw data persistence,
and traceability for Master's thesis reproducibility.

Folder Structure (per run):
    results/run_YYYYMMDD_HHMMSS/
        ├── metadata.json           # Git hash, config, environment
        ├── raw/                    # Raw per-request/artifact/threat data
        │   ├── experiment_a_raw.json
        │   ├── experiment_b_raw.json
        │   └── experiment_c_raw.json
        ├── summary/                # Aggregated statistics
        │   ├── experiment_a_summary.json
        │   ├── experiment_b_summary.json
        │   ├── experiment_c_summary.json
        │   └── all_experiments_summary.json
        ├── logs/                   # Execution logs
        │   ├── experiment.log      # High-level experiment events
        │   └── httpx.log          # HTTP request debugging
        └── figures/                # Generated visualizations (optional)
"""

import json
import logging
import subprocess
import sys
from dataclasses import asdict, is_dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

import platform


class ResultManager:
    """Manages all experimental output for a single run."""
    
    def __init__(self, base_dir: Path, run_timestamp: Optional[str] = None):
        """
        Initialize result manager for a specific experimental run.
        
        Args:
            base_dir: Base results directory (e.g., experiment_main/results)
            run_timestamp: Timestamp string (YYYYMMDD_HHMMSS) or None for auto-generate
        """
        self.base_dir = Path(base_dir)
        self.run_timestamp = run_timestamp or datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Create run directory
        self.run_dir = self.base_dir / f"run_{self.run_timestamp}"
        self.raw_dir = self.run_dir / "raw"
        self.summary_dir = self.run_dir / "summary"
        self.logs_dir = self.run_dir / "logs"
        self.figures_dir = self.run_dir / "figures"
        
        # Create all directories
        for directory in [self.run_dir, self.raw_dir, self.summary_dir, 
                         self.logs_dir, self.figures_dir]:
            directory.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        self._setup_logging()
        
        # Generate metadata
        self.metadata = self._generate_metadata()
        self._save_metadata()
    
    def _setup_logging(self):
        """Configure logging for this experimental run."""
        # Remove existing handlers to avoid duplicates
        root_logger = logging.getLogger()
        for handler in root_logger.handlers[:]:
            root_logger.removeHandler(handler)
        
        # Experiment-level logger (high-level events)
        experiment_log = self.logs_dir / "experiment.log"
        experiment_handler = logging.FileHandler(experiment_log)
        experiment_handler.setFormatter(
            logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        )
        experiment_handler.setLevel(logging.INFO)
        
        # httpx logger (network debugging)
        httpx_log = self.logs_dir / "httpx.log"
        httpx_handler = logging.FileHandler(httpx_log)
        httpx_handler.setFormatter(
            logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        )
        httpx_handler.addFilter(lambda record: record.name.startswith('httpx'))
        
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(
            logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        )
        
        # Configure root logger
        root_logger.setLevel(logging.INFO)
        root_logger.addHandler(experiment_handler)
        root_logger.addHandler(httpx_handler)
        root_logger.addHandler(console_handler)
        
        self.logger = logging.getLogger(__name__)
        self.logger.info(f"Initialized result manager for run: {self.run_timestamp}")
        self.logger.info(f"Output directory: {self.run_dir}")
    
    def _generate_metadata(self) -> Dict[str, Any]:
        """Generate metadata for this experimental run."""
        metadata = {
            "run_timestamp": self.run_timestamp,
            "run_date": datetime.now().isoformat(),
            "environment": {
                "python_version": sys.version,
                "platform": platform.platform(),
                "processor": platform.processor(),
                "machine": platform.machine(),
            },
            "git": self._get_git_info(),
            "structure": {
                "raw_dir": str(self.raw_dir.relative_to(self.run_dir)),
                "summary_dir": str(self.summary_dir.relative_to(self.run_dir)),
                "logs_dir": str(self.logs_dir.relative_to(self.run_dir)),
                "figures_dir": str(self.figures_dir.relative_to(self.run_dir)),
            }
        }
        return metadata
    
    def _get_git_info(self) -> Dict[str, Any]:
        """Get git repository information."""
        try:
            commit_hash = subprocess.check_output(
                ['git', 'rev-parse', 'HEAD'],
                stderr=subprocess.DEVNULL
            ).decode('utf-8').strip()
            
            branch = subprocess.check_output(
                ['git', 'rev-parse', '--abbrev-ref', 'HEAD'],
                stderr=subprocess.DEVNULL
            ).decode('utf-8').strip()
            
            # Check for uncommitted changes
            status = subprocess.check_output(
                ['git', 'status', '--porcelain'],
                stderr=subprocess.DEVNULL
            ).decode('utf-8').strip()
            
            return {
                "commit_hash": commit_hash,
                "branch": branch,
                "has_uncommitted_changes": len(status) > 0,
                "status_summary": status[:200] if status else "Clean working tree"
            }
        except Exception as e:
            return {
                "error": f"Could not retrieve git info: {str(e)}",
                "commit_hash": "unknown",
                "branch": "unknown"
            }
    
    def _save_metadata(self):
        """Save metadata to JSON file."""
        metadata_file = self.run_dir / "metadata.json"
        with open(metadata_file, 'w') as f:
            json.dump(self.metadata, f, indent=2)
        self.logger.info(f"Saved metadata to {metadata_file}")
    
    def update_metadata(self, key: str, value: Any):
        """Update metadata with experiment configuration."""
        self.metadata[key] = value
        self._save_metadata()
    
    def save_raw_data(self, experiment_name: str, raw_results: List[Any]) -> Path:
        """
        Save raw experimental data (per-request/artifact/threat results).
        
        Args:
            experiment_name: 'experiment_a', 'experiment_b', or 'experiment_c'
            raw_results: List of result objects (PerformanceResult, IntegrityTestResult, etc.)
        
        Returns:
            Path to saved raw data file
        """
        raw_file = self.raw_dir / f"{experiment_name}_raw.json"
        
        # Convert dataclass objects to dictionaries
        raw_records = []
        for result in raw_results:
            if is_dataclass(result):
                raw_records.append(asdict(result))
            elif isinstance(result, dict):
                raw_records.append(result)
            else:
                # Fallback: try to convert to dict
                raw_records.append(result.__dict__)
        
        with open(raw_file, 'w') as f:
            json.dump(raw_records, f, indent=2)
        
        self.logger.info(f"Saved {len(raw_records)} raw records to {raw_file.name}")
        return raw_file
    
    def save_summary(self, experiment_name: str, summary_data: Dict[str, Any], 
                    raw_data_filename: Optional[str] = None) -> Path:
        """
        Save experiment summary with reference to raw data.
        
        Args:
            experiment_name: 'experiment_a', 'experiment_b', or 'experiment_c'
            summary_data: Aggregated statistics and analysis
            raw_data_filename: Filename of corresponding raw data
        
        Returns:
            Path to saved summary file
        """
        summary_file = self.summary_dir / f"{experiment_name}_summary.json"
        
        # Add traceability metadata
        if raw_data_filename:
            summary_data["_traceability"] = {
                "raw_data_file": f"../raw/{raw_data_filename}",
                "raw_data_count": summary_data.get("total_measurements", "unknown"),
                "aggregation_timestamp": datetime.now().isoformat(),
            }
        
        with open(summary_file, 'w') as f:
            json.dump(summary_data, f, indent=2)
        
        self.logger.info(f"Saved summary to {summary_file.name}")
        return summary_file
    
    def save_combined_summary(self, all_summaries: Dict[str, Any]) -> Path:
        """Save combined summary of all experiments."""
        combined_file = self.summary_dir / "all_experiments_summary.json"
        
        all_summaries["_metadata"] = {
            "run_timestamp": self.run_timestamp,
            "combined_at": datetime.now().isoformat(),
        }
        
        with open(combined_file, 'w') as f:
            json.dump(all_summaries, f, indent=2)
        
        self.logger.info(f"Saved combined summary to {combined_file.name}")
        return combined_file
    
    def get_raw_file_path(self, experiment_name: str) -> Path:
        """Get path for raw data file."""
        return self.raw_dir / f"{experiment_name}_raw.json"
    
    def get_summary_file_path(self, experiment_name: str) -> Path:
        """Get path for summary file."""
        return self.summary_dir / f"{experiment_name}_summary.json"
    
    def create_run_summary(self) -> Dict[str, Any]:
        """Create a summary of the entire experimental run."""
        return {
            "run_timestamp": self.run_timestamp,
            "run_directory": str(self.run_dir),
            "metadata_file": str(self.run_dir / "metadata.json"),
            "raw_data_files": [str(f.relative_to(self.run_dir)) for f in self.raw_dir.glob("*.json")],
            "summary_files": [str(f.relative_to(self.run_dir)) for f in self.summary_dir.glob("*.json")],
            "log_files": [str(f.relative_to(self.run_dir)) for f in self.logs_dir.glob("*.log")],
        }
    
    def finalize(self):
        """Finalize the experimental run."""
        run_summary = self.create_run_summary()
        summary_file = self.run_dir / "RUN_SUMMARY.md"
        
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write(f"# Experimental Run Summary\n\n")
            f.write(f"**Run ID:** {self.run_timestamp}\n")
            f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            f.write(f"## Directory Structure\n\n")
            f.write(f"```\n")
            f.write(f"{self.run_dir.name}/\n")
            f.write(f"├── metadata.json\n")
            f.write(f"├── raw/\n")
            for raw_file in sorted(self.raw_dir.glob("*.json")):
                f.write(f"│   ├── {raw_file.name}\n")
            f.write(f"├── summary/\n")
            for summary_file in sorted(self.summary_dir.glob("*.json")):
                f.write(f"│   ├── {summary_file.name}\n")
            f.write(f"├── logs/\n")
            for log_file in sorted(self.logs_dir.glob("*.log")):
                f.write(f"│   ├── {log_file.name}\n")
            f.write(f"└── figures/\n")
            f.write(f"```\n\n")
            
            f.write(f"## File Descriptions\n\n")
            f.write(f"### Raw Data\n")
            f.write(f"- **Purpose:** Individual measurement records (per-request/artifact/threat)\n")
            f.write(f"- **Format:** JSON arrays with one record per measurement\n")
            f.write(f"- **Use for:** Detailed analysis, verification, thesis appendix\n\n")
            
            f.write(f"### Summary Data\n")
            f.write(f"- **Purpose:** Aggregated statistics for thesis presentation\n")
            f.write(f"- **Format:** JSON with framework_stats, statistical_tests\n")
            f.write(f"- **Use for:** Tables, figures, comparative analysis\n\n")
            
            f.write(f"### Logs\n")
            f.write(f"- **experiment.log:** High-level experiment events\n")
            f.write(f"- **httpx.log:** HTTP request debugging\n\n")
            
            f.write(f"## Traceability\n\n")
            f.write(f"All summary statistics in `summary/` are derived from raw data in `raw/`.\n")
            f.write(f"Each summary file references its corresponding raw data file.\n\n")
            
            f.write(f"## Git Information\n\n")
            git_info = self.metadata.get("git", {})
            f.write(f"- **Commit:** {git_info.get('commit_hash', 'unknown')}\n")
            f.write(f"- **Branch:** {git_info.get('branch', 'unknown')}\n")
            f.write(f"- **Clean:** {not git_info.get('has_uncommitted_changes', True)}\n")
        
        self.logger.info(f"Finalized experimental run: {self.run_dir}")
        self.logger.info(f"Summary saved to {summary_file}")


if __name__ == "__main__":
    # Test the result manager
    from pathlib import Path
    
    test_dir = Path(__file__).parent.parent / "results"
    manager = ResultManager(test_dir)
    
    # Simulate saving raw data
    test_data = [
        {"request_id": i, "latency_ms": 100 + i * 10}
        for i in range(10)
    ]
    
    raw_file = manager.save_raw_data("experiment_a", test_data)
    print(f"Saved raw data to: {raw_file}")
    
    # Simulate saving summary
    summary = {
        "mean_latency": 145.0,
        "sample_size": 10,
    }
    summary_file = manager.save_summary("experiment_a", summary, raw_file.name)
    print(f"Saved summary to: {summary_file}")
    
    manager.finalize()
    print(f"Run complete: {manager.run_dir}")
