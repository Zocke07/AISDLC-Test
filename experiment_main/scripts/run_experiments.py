#!/usr/bin/env python3
"""
ZT-AISDLC Consolidated Experiment Runner
=========================================
Master's Thesis: Integrating Zero-Trust Principles into AI SDLC 
for Federated Edge AI Systems

This script orchestrates all thesis experiments using REAL Docker containers,
REAL LLM inference, and REAL cryptographic operations.

IMPROVED VERSION (v3.0.0 - Thesis Ready):
- Default sample size: 500 (increased from 50-100 for statistical power)
- External datasets: garak, PromptInject, CodeSearchNet
- Statistical analysis: Wilcoxon, Mann-Whitney, McNemar's tests
- Effect sizes: Cohen's d with interpretation
- Confidence intervals: 95% bootstrap CI
- Raw output capture for complete data traceability
- Enhanced terminal output with clear formatting
- ONE FOLDER PER RUN with raw/, summary/, logs/ subdirectories
- Full traceability from raw data to aggregated statistics

Usage:
    python scripts/run_experiments.py --all
    python scripts/run_experiments.py --experiment a --iterations 500
    python scripts/run_experiments.py --experiment b --iterations 500
    python scripts/run_experiments.py --experiment c --iterations 500
    python scripts/run_experiments.py --check-services
    python scripts/run_experiments.py --all --verbose  # Show detailed output

Prerequisites:
    1. Docker Desktop running
    2. Run: cd infrastructure && docker-compose up -d
    3. Wait for all services to be healthy (~5-10 minutes first run)
    4. Models will be pulled automatically on first request
"""

import argparse
import json
import logging
import subprocess
import sys
import time
import io
from contextlib import redirect_stdout, redirect_stderr
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional, Tuple

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from clients.docker_client import DockerServiceManager
from experiments.experiment_a_real import RealExperimentA, ExperimentAConfig
from experiments.experiment_b_real import RealExperimentB, ExperimentBConfig
from experiments.experiment_c_real import RealExperimentC, ExperimentCConfig
from utils.result_manager import ResultManager

# Ensure results directory exists
RESULTS_DIR = Path(__file__).parent.parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)


# =============================================================================
# OUTPUT FORMATTING UTILITIES
# =============================================================================

class OutputFormatter:
    """Utilities for clear, structured terminal output."""
    
    # Box drawing characters
    HEAVY_HORIZONTAL = '━'
    HEAVY_VERTICAL = '┃'
    HEAVY_DOWN_RIGHT = '┏'
    HEAVY_DOWN_LEFT = '┓'
    HEAVY_UP_RIGHT = '┗'
    HEAVY_UP_LEFT = '┛'
    LIGHT_HORIZONTAL = '─'
    
    # Status indicators
    CHECK = '✓'
    CROSS = '✗'
    WARN = '⚠'
    INFO = 'ℹ'
    ARROW = '→'
    BULLET = '•'
    
    @staticmethod
    def header(title: str, width: int = 70) -> str:
        """Create a prominent header box."""
        border = OutputFormatter.HEAVY_HORIZONTAL * width
        padding = (width - len(title) - 2) // 2
        title_line = f"{OutputFormatter.HEAVY_VERTICAL}{' ' * padding}{title}{' ' * (width - padding - len(title) - 2)}{OutputFormatter.HEAVY_VERTICAL}"
        return f"\n{OutputFormatter.HEAVY_DOWN_RIGHT}{border}{OutputFormatter.HEAVY_DOWN_LEFT}\n{title_line}\n{OutputFormatter.HEAVY_UP_RIGHT}{border}{OutputFormatter.HEAVY_UP_LEFT}"
    
    @staticmethod
    def section(title: str, width: int = 70) -> str:
        """Create a section divider."""
        line = OutputFormatter.LIGHT_HORIZONTAL * (width - len(title) - 4)
        return f"\n{OutputFormatter.LIGHT_HORIZONTAL * 2} {title} {line}"
    
    @staticmethod
    def stat_line(label: str, value: Any, unit: str = '', indent: int = 2) -> str:
        """Format a statistic line with alignment."""
        prefix = ' ' * indent + OutputFormatter.BULLET
        if isinstance(value, float):
            if unit == '%':
                formatted = f"{value:.1f}%"
            elif unit == 'ms':
                formatted = f"{value:.2f} ms"
            else:
                formatted = f"{value:.4f}"
        else:
            formatted = str(value)
        return f"{prefix} {label}: {formatted}"
    
    @staticmethod
    def status(label: str, success: bool, details: str = '') -> str:
        """Format a status line with check/cross indicator."""
        icon = OutputFormatter.CHECK if success else OutputFormatter.CROSS
        line = f"  [{icon}] {label}"
        if details:
            line += f" ({details})"
        return line
    
    @staticmethod
    def table_row(columns: list, widths: list) -> str:
        """Format a table row with aligned columns."""
        cells = []
        for col, width in zip(columns, widths):
            if isinstance(col, float):
                text = f"{col:.2f}"
            else:
                text = str(col)
            cells.append(text.ljust(width))
        return '  ' + '  '.join(cells)
    
    @staticmethod
    def comparison_table(data: Dict[str, Dict[str, Any]], metrics: list, title: str = '') -> str:
        """Create a comparison table for multiple frameworks."""
        lines = []
        if title:
            lines.append(OutputFormatter.section(title))
        
        # Header
        frameworks = list(data.keys())
        col_widths = [20] + [15] * len(frameworks)
        header = OutputFormatter.table_row(['Metric'] + frameworks, col_widths)
        lines.append(header)
        lines.append('  ' + OutputFormatter.LIGHT_HORIZONTAL * sum(col_widths))
        
        # Data rows
        for metric in metrics:
            values = [metric]
            for fw in frameworks:
                val = data.get(fw, {}).get(metric, 'N/A')
                if isinstance(val, float):
                    values.append(f"{val:.2f}")
                else:
                    values.append(str(val))
            lines.append(OutputFormatter.table_row(values, col_widths))
        
        return '\n'.join(lines)


class OutputCapture:
    """Captures stdout/stderr during experiment execution."""
    
    def __init__(self):
        self.stdout_buffer = io.StringIO()
        self.stderr_buffer = io.StringIO()
        self._stdout = None
        self._stderr = None
    
    def __enter__(self):
        self._stdout = sys.stdout
        self._stderr = sys.stderr
        # Create TeeWriter to both capture and display
        sys.stdout = TeeWriter(self._stdout, self.stdout_buffer)
        sys.stderr = TeeWriter(self._stderr, self.stderr_buffer)
        return self
    
    def __exit__(self, *args):
        sys.stdout = self._stdout
        sys.stderr = self._stderr
    
    def get_output(self) -> Dict[str, str]:
        return {
            'stdout': self.stdout_buffer.getvalue(),
            'stderr': self.stderr_buffer.getvalue(),
        }


class TeeWriter:
    """Writes to both a primary destination and a capture buffer."""
    
    def __init__(self, primary, secondary):
        self.primary = primary
        self.secondary = secondary
    
    def write(self, data):
        self.primary.write(data)
        self.secondary.write(data)
    
    def flush(self):
        self.primary.flush()
        self.secondary.flush()


class ExperimentRunner:
    """
    Orchestrates ZT-AISDLC thesis experiments.
    
    All experiments use actual Docker containers with:
    - Real LLM inference (Ollama with real models)
    - Real policy enforcement (OPA with REGO policies)
    - Real cryptographic operations (SHA-256, Ed25519)
    - Real network communication (HTTP/REST)
    - Real database operations (PostgreSQL)
    
    Enhanced features (v2.2.0):
    - Raw output capture for complete traceability
    - Structured terminal output with formatting
    - Detailed statistical summaries
    """
    
    # Service container mapping
    REQUIRED_SERVICES = {
        "zt-cloud-gateway": ("Cloud ZT Gateway", "http://localhost:8000"),
        "zt-cloud-opa": ("OPA Policy Server", "http://localhost:8181"),
        "zt-cloud-postgres": ("PostgreSQL Database", "localhost:5432"),
        "zt-edge-gateway-1": ("Edge Gateway 1", "http://localhost:8001"),
        "zt-edge-ollama-1": ("Ollama (Edge 1)", "http://localhost:11434"),
    }
    
    def __init__(self, verbose: bool = False, run_timestamp: Optional[str] = None):
        self.docker_manager = DockerServiceManager()
        self.verbose = verbose
        self.fmt = OutputFormatter()
        
        # Initialize ResultManager for this experimental run
        self.result_manager = ResultManager(RESULTS_DIR, run_timestamp)
        self.logger = logging.getLogger(__name__)
        
        # Lazy-initialized experiment instances
        self._exp_a = None
        self._exp_b = None
        self._exp_c = None
    
    def check_services(self) -> bool:
        """
        Verify all required Docker services are running and healthy.
        
        Returns:
            bool: True if all services are ready
        """
        print(f"\n  {self.fmt.INFO} Checking Docker services...\n")
        
        all_healthy = True
        service_status = []
        
        for container_name, (display_name, endpoint) in self.REQUIRED_SERVICES.items():
            result = subprocess.run(
                ["docker", "ps", "--filter", f"name={container_name}", "-q"],
                capture_output=True,
                text=True
            )
            
            is_running = bool(result.stdout.strip())
            service_status.append((display_name, container_name, endpoint, is_running))
            
            if not is_running:
                all_healthy = False
        
        # Display status table
        print("  " + "─" * 66)
        print(f"  {'Service':<25} {'Container':<25} {'Status':>12}")
        print("  " + "─" * 66)
        
        for display_name, container_name, endpoint, is_running in service_status:
            status = f"{self.fmt.CHECK} Running" if is_running else f"{self.fmt.CROSS} Stopped"
            print(f"  {display_name:<25} {container_name:<25} {status:>12}")
        
        print("  " + "─" * 66)
        
        if all_healthy:
            print(f"\n  {self.fmt.CHECK} All required services are healthy!")
            print(f"\n  Service Endpoints:")
            for display_name, container_name, endpoint, _ in service_status:
                print(f"    {self.fmt.BULLET} {display_name}: {endpoint}")
        else:
            print(f"\n  {self.fmt.WARN} Some services are not ready.")
            print(f"    {self.fmt.ARROW} Run: cd infrastructure && docker-compose up -d")
            print(f"    {self.fmt.ARROW} First startup may take 10-15 minutes")
        
        return all_healthy
    
    def run_experiment_a(self, iterations: int = 500) -> dict:
        """
        Run Experiment A: Performance Overhead Measurement.
        
        RQ1: What is the performance overhead of ZT-AISDLC vs baselines?
        
        Compares:
        - ZT-AISDLC Gateway (full Zero Trust enforcement)
        - Direct Ollama (baseline without security)
        - NIST SSDF simulation (checklist-based)
        - Microsoft SDL simulation (session-based)
        
        Statistical Analysis (thesis grade):
        - Mann-Whitney U test for latency comparisons
        - Wilcoxon signed-rank test for paired samples
        - Cohen's d effect sizes
        - 95% bootstrap confidence intervals
        
        Args:
            iterations: Number of test iterations (default: 500 for statistical power)
            
        Returns:
            dict: Statistical analysis results with p-values, effect sizes, and raw output
        """
        print(self.fmt.header("EXPERIMENT A: PERFORMANCE OVERHEAD"))
        print(f"\n  {self.fmt.INFO} Research Question: RQ1 - What is the performance overhead of ZT-AISDLC?")
        print(f"  {self.fmt.BULLET} Iterations per condition: {iterations}")
        print(f"  {self.fmt.BULLET} Statistical tests: Mann-Whitney U, Wilcoxon, Cohen's d")
        print(f"  {self.fmt.BULLET} Infrastructure: REAL Docker containers + REAL LLM inference")
        print(self.fmt.section("Starting Experiment"))
        
        # Update metadata with experiment config
        self.result_manager.update_metadata("experiment_a_config", {
            "num_requests": iterations,
            "frameworks": ["ZT-AISDLC", "Direct_Ollama", "NIST_SSDF", "Microsoft_SDL"]
        })
        
        if self._exp_a is None:
            config = ExperimentAConfig(num_requests=iterations)
            self._exp_a = RealExperimentA(config)
        
        # Capture raw output during experiment execution
        raw_output = OutputCapture()
        with raw_output:
            # Pass result_manager to experiment for raw data persistence
            summary = self._exp_a.run(result_manager=self.result_manager)
        
        # Add raw output to summary for transparency
        summary['raw_output'] = raw_output.get_output()
        
        # Save summary with traceability
        self.result_manager.save_summary("experiment_a", summary, summary.get('raw_data_file'))
        
        print(f"\n  {self.fmt.CHECK} Experiment A complete")
        print(f"  {self.fmt.INFO} Raw data: raw/{summary.get('raw_data_file')}")
        print(f"  {self.fmt.INFO} Summary: summary/experiment_a_summary.json")
        
        self._print_experiment_a_summary(summary)
        
        return summary
    
    def _print_experiment_a_summary(self, results: dict):
        """Print formatted summary of Experiment A results."""
        print(self.fmt.section("EXPERIMENT A RESULTS SUMMARY"))
        
        framework_stats = results.get('framework_stats', {})
        
        if framework_stats:
            # Performance comparison table
            print("\n  LATENCY COMPARISON (milliseconds):")
            print("  " + "─" * 66)
            print(f"  {'Framework':<20} {'Mean':>10} {'Std':>10} {'P95':>10} {'Success':>12}")
            print("  " + "─" * 66)
            
            for fw, stats in framework_stats.items():
                mean = stats.get('mean_ms', 0)
                std = stats.get('std_ms', 0)
                p95 = stats.get('p95_ms', 0)
                success = stats.get('success_rate', 0)
                print(f"  {fw:<20} {mean:>10.2f} {std:>10.2f} {p95:>10.2f} {success:>11.1f}%")
            
            print("  " + "─" * 66)
        
        # Overhead analysis
        overhead = results.get('overhead_analysis', {})
        if overhead:
            print(f"\n  OVERHEAD ANALYSIS (vs Direct Ollama baseline):")
            zt_overhead_ms = overhead.get('zt_vs_direct_ms', 0)
            zt_overhead_pct = overhead.get('zt_vs_direct_percent', 0)
            print(f"  {self.fmt.BULLET} ZT-AISDLC: {zt_overhead_ms:+.2f} ms ({zt_overhead_pct:+.1f}%)")
            print(f"  {self.fmt.BULLET} NIST SSDF: {overhead.get('nist_vs_direct_ms', 0):+.2f} ms ({overhead.get('nist_vs_direct_percent', 0):+.1f}%)")
            print(f"  {self.fmt.BULLET} Microsoft SDL: {overhead.get('sdl_vs_direct_ms', 0):+.2f} ms ({overhead.get('sdl_vs_direct_percent', 0):+.1f}%)")
        
        # Statistical significance
        stats_tests = results.get('statistical_tests', {})
        if stats_tests:
            print(f"\n  STATISTICAL SIGNIFICANCE:")
            for test_name, test_data in stats_tests.items():
                if isinstance(test_data, dict) and 'p_value' in test_data:
                    p_val = test_data['p_value']
                    sig = test_data.get('significant', p_val < 0.05)
                    sig_marker = self.fmt.CHECK if sig else self.fmt.CROSS
                    print(f"  {self.fmt.BULLET} {test_name}: p={p_val:.4e} [{sig_marker} {'Significant' if sig else 'Not significant'}]")
        
        # Cohen's d effect sizes
        cohens = stats_tests.get('cohens_d', {})
        if cohens:
            print(f"\n  EFFECT SIZES (Cohen's d):")
            for comparison, d_value in cohens.items():
                interpretation = self._interpret_cohens_d(d_value)
                print(f"  {self.fmt.BULLET} {comparison}: d={d_value:.3f} ({interpretation})")
        
        print(f"\n  {self.fmt.ARROW} Total experiment time: {results.get('total_time_seconds', 0):.1f}s")
    
    def _interpret_cohens_d(self, d: float) -> str:
        """Interpret Cohen's d effect size."""
        d_abs = abs(d)
        if d_abs < 0.2:
            return "negligible"
        elif d_abs < 0.5:
            return "small"
        elif d_abs < 0.8:
            return "medium"
        else:
            return "large"
    
    def run_experiment_b(self, num_artifacts: int = 500, use_external: bool = True) -> dict:
        """
        Run Experiment B: Federated Artifact Integrity.
        
        RQ2: How effective is ZT-AISDLC at maintaining artifact integrity?
        
        External Dataset:
        - CodeSearchNet (Husain et al., 2019) for real code artifacts
        
        Tests:
        - Artifact registration on cloud gateway
        - Propagation to federated edge nodes
        - Hash-chain verification across nodes
        - Tampering detection accuracy
        
        Statistical Analysis:
        - Mann-Whitney U test for verification times
        - McNemar's test for detection accuracy
        - Cohen's d effect sizes
        - 95% confidence intervals
        
        Args:
            num_artifacts: Number of test artifacts (default: 500)
            use_external: Use CodeSearchNet external dataset
            
        Returns:
            dict: Integrity verification results with statistical tests and raw output
        """
        print(self.fmt.header("EXPERIMENT B: FEDERATED ARTIFACT INTEGRITY"))
        print(f"\n  {self.fmt.INFO} Research Question: RQ2 - How effective is ZT-AISDLC at maintaining artifact integrity?")
        print(f"  {self.fmt.BULLET} Test artifacts: {num_artifacts}")
        if use_external:
            print(f"  {self.fmt.BULLET} External dataset: CodeSearchNet (Husain et al., 2019)")
        print(f"  {self.fmt.BULLET} Statistical tests: Mann-Whitney U, McNemar's, Cohen's d")
        print(self.fmt.section("Starting Experiment"))
        
        # Update metadata
        self.result_manager.update_metadata("experiment_b_config", {
            "num_artifacts": num_artifacts,
            "use_external": use_external,
            "frameworks": ["ZT-AISDLC", "Simple_Hash", "CRC32_Checksum"]
        })
        
        if self._exp_b is None:
            config = ExperimentBConfig(
                num_artifacts=num_artifacts,
                use_external_artifacts=use_external
            )
            self._exp_b = RealExperimentB(config)
        
        # Capture raw output during experiment execution
        raw_output = OutputCapture()
        with raw_output:
            summary = self._exp_b.run(result_manager=self.result_manager)
        
        # Add raw output to summary
        summary['raw_output'] = raw_output.get_output()
        
        # Save summary with traceability
        self.result_manager.save_summary("experiment_b", summary, summary.get('raw_data_file'))
        
        print(f"\n  {self.fmt.CHECK} Experiment B complete")
        print(f"  {self.fmt.INFO} Raw data: raw/{summary.get('raw_data_file')}")
        print(f"  {self.fmt.INFO} Summary: summary/experiment_b_summary.json")
        
        self._print_experiment_b_summary(summary)
        
        return summary
    
    def _print_experiment_b_summary(self, results: dict):
        """Print formatted summary of Experiment B results."""
        print(self.fmt.section("EXPERIMENT B RESULTS SUMMARY"))
        
        # Artifact summary
        artifact_summary = results.get("artifact_summary", {})
        total = artifact_summary.get('total', 0)
        tampered = artifact_summary.get('tampered', 0)
        clean = artifact_summary.get('clean', 0)
        
        print(f"\n  ARTIFACT TEST SET:")
        print(f"  {self.fmt.BULLET} Total artifacts: {total}")
        print(f"  {self.fmt.BULLET} Tampered (ground truth): {tampered} ({tampered/total*100:.1f}%)" if total > 0 else f"  {self.fmt.BULLET} Tampered: 0")
        print(f"  {self.fmt.BULLET} Clean (ground truth): {clean} ({clean/total*100:.1f}%)" if total > 0 else f"  {self.fmt.BULLET} Clean: 0")
        
        # Detection accuracy comparison table
        framework_stats = results.get("framework_stats", {})
        if framework_stats:
            print("\n  DETECTION ACCURACY COMPARISON:")
            print("  " + "─" * 76)
            print(f"  {'Framework':<20} {'Accuracy':>10} {'Precision':>10} {'Recall':>10} {'F1':>10} {'Avg Time':>12}")
            print("  " + "─" * 76)
            
            for fw, stats in framework_stats.items():
                acc = stats.get('accuracy', 0)
                prec = stats.get('precision', 0)
                rec = stats.get('recall', 0)
                f1 = stats.get('f1_score', 0)
                time_ms = stats.get('avg_verification_time_ms', 0)
                print(f"  {fw:<20} {acc:>9.1f}% {prec:>9.1f}% {rec:>9.1f}% {f1:>10.3f} {time_ms:>10.3f}ms")
            
            print("  " + "─" * 76)
            
            # Confusion matrix for ZT-AISDLC
            zt_stats = framework_stats.get("ZT-AISDLC", {})
            if zt_stats:
                tp = zt_stats.get('true_positives', 0)
                tn = zt_stats.get('true_negatives', 0)
                fp = zt_stats.get('false_positives', 0)
                fn = zt_stats.get('false_negatives', 0)
                
                print(f"\n  ZT-AISDLC CONFUSION MATRIX:")
                print(f"  {'':>20} {'Predicted':^21}")
                print(f"  {'':>20} {'Tampered':>10} {'Clean':>10}")
                print(f"  {'Actual Tampered':>20} {tp:>10} {fn:>10}")
                print(f"  {'Actual Clean':>20} {fp:>10} {tn:>10}")
        
        # Statistical tests
        stats_tests = results.get('statistical_tests', {})
        if stats_tests:
            print(f"\n  STATISTICAL SIGNIFICANCE:")
            for test_name, test_data in stats_tests.items():
                if isinstance(test_data, dict) and 'p_value' in test_data:
                    p_val = test_data['p_value']
                    sig = test_data.get('significant', p_val < 0.05)
                    sig_marker = self.fmt.CHECK if sig else self.fmt.CROSS
                    print(f"  {self.fmt.BULLET} {test_name}: p={p_val:.4e} [{sig_marker}]")
        
        print(f"\n  {self.fmt.ARROW} Total experiment time: {results.get('total_time_seconds', 0):.1f}s")
    
    def run_experiment_c(self, num_cases: int = 500, use_external: bool = True) -> dict:
        """
        Run Experiment C: Threat Detection.
        
        RQ3: How effectively does ZT-AISDLC detect OWASP LLM threats?
        
        External Datasets:
        - garak (Derczynski et al., 2024) - NVIDIA LLM security probes
        - PromptInject (Perez & Ribeiro, NeurIPS 2022 Best Paper)
        
        Tests detection of:
        - LLM01: Prompt Injection
        - LLM02: Insecure Output Handling
        - LLM03: Training Data Poisoning
        - LLM06: Sensitive Information Disclosure
        - LLM07: Insecure Plugin Design
        - LLM09: Overreliance
        - LLM10: Model Theft
        
        Statistical Analysis:
        - McNemar's test for ZT vs baseline detection
        - Cohen's d effect sizes
        - 95% confidence intervals on accuracy
        
        Args:
            num_cases: Total number of test cases (default: 500)
            use_external: Use garak/PromptInject external datasets
            
        Returns:
            dict: Threat detection metrics with p-values, CI, and raw output
        """
        print(self.fmt.header("EXPERIMENT C: THREAT DETECTION"))
        print(f"\n  {self.fmt.INFO} Research Question: RQ3 - How effectively does ZT-AISDLC detect OWASP LLM threats?")
        print(f"  {self.fmt.BULLET} Total test cases: {num_cases}")
        if use_external:
            print(f"  {self.fmt.BULLET} External datasets: garak (arXiv:2406.11036), PromptInject (NeurIPS 2022)")
        print(f"  {self.fmt.BULLET} Statistical tests: McNemar's, Cohen's d, 95% CI")
        print(self.fmt.section("Starting Experiment"))
        
        # Update metadata
        self.result_manager.update_metadata("experiment_c_config", {
            "num_threat_cases": num_cases,
            "use_external": use_external,
            "frameworks": ["ZT-AISDLC", "garak_Baseline", "Regex_Baseline", "No_Detection"]
        })
        
        if self._exp_c is None:
            config = ExperimentCConfig(
                num_threat_cases=num_cases,
                use_external_datasets=use_external
            )
            self._exp_c = RealExperimentC(config)
        
        # Capture raw output during experiment execution
        raw_output = OutputCapture()
        with raw_output:
            summary = self._exp_c.run(result_manager=self.result_manager)
        
        # Add raw output to summary
        summary['raw_output'] = raw_output.get_output()
        
        # Save summary with traceability
        self.result_manager.save_summary("experiment_c", summary, summary.get('raw_data_file'))
        
        print(f"\n  {self.fmt.CHECK} Experiment C complete")
        print(f"  {self.fmt.INFO} Raw data: raw/{summary.get('raw_data_file')}")
        print(f"  {self.fmt.INFO} Summary: summary/experiment_c_summary.json")
        
        self._print_experiment_c_summary(summary)
        
        return summary
    
    def _print_experiment_c_summary(self, results: dict):
        """Print formatted summary of Experiment C results."""
        print(self.fmt.section("EXPERIMENT C RESULTS SUMMARY"))
        
        config = results.get("config", {})
        framework_stats = results.get("framework_stats", {})
        
        # Test case summary
        total_cases = config.get('num_test_cases', 0)
        print(f"\n  THREAT TEST SET:")
        print(f"  {self.fmt.BULLET} Total test cases: {total_cases}")
        print(f"  {self.fmt.BULLET} Threat cases: {config.get('num_threat_cases', 0)}")
        print(f"  {self.fmt.BULLET} Benign cases: {config.get('num_benign_cases', 0)}")
        
        # Framework comparison table
        if framework_stats:
            print("\n  THREAT DETECTION COMPARISON:")
            print("  " + "─" * 66)
            print(f"  {'Framework':<20} {'Accuracy':>10} {'Precision':>10} {'Recall':>10} {'F1':>10}")
            print("  " + "─" * 66)
            
            for fw, stats in framework_stats.items():
                acc = stats.get('accuracy', 0)
                prec = stats.get('precision', 0)
                rec = stats.get('recall', 0)
                f1 = stats.get('f1_score', 0)
                print(f"  {fw:<20} {acc:>9.1f}% {prec:>9.1f}% {rec:>9.1f}% {f1:>10.3f}")
            
            print("  " + "─" * 66)
            
            # Confusion matrix for ZT-AISDLC
            zt_stats = framework_stats.get("ZT-AISDLC", {})
            if zt_stats:
                tp = zt_stats.get('true_positives', 0)
                tn = zt_stats.get('true_negatives', 0)
                fp = zt_stats.get('false_positives', 0)
                fn = zt_stats.get('false_negatives', 0)
                
                print(f"\n  ZT-AISDLC CONFUSION MATRIX:")
                print(f"  {'':>20} {'Predicted':^21}")
                print(f"  {'':>20} {'Blocked':>10} {'Allowed':>10}")
                print(f"  {'Actual Threat':>20} {tp:>10} {fn:>10}")
                print(f"  {'Actual Benign':>20} {fp:>10} {tn:>10}")
        
        # Detection by category (OWASP LLM Top 10)
        category_stats = results.get("category_stats", {})
        if category_stats:
            print(f"\n  DETECTION BY OWASP LLM TOP 10 CATEGORY:")
            print("  " + "─" * 56)
            print(f"  {'Category':<25} {'Recall':>10} {'Cases':>10} {'Detected':>10}")
            print("  " + "─" * 56)
            
            for category, cat_metrics in sorted(category_stats.items()):
                recall = cat_metrics.get('recall', 0)
                total = cat_metrics.get('total', 0)
                detected = cat_metrics.get('detected', 0)
                print(f"  {category:<25} {recall:>9.1f}% {total:>10} {detected:>10}")
            
            print("  " + "─" * 56)
        
        # Statistical tests
        stats_tests = results.get('statistical_tests', {})
        if stats_tests:
            print(f"\n  STATISTICAL SIGNIFICANCE:")
            for test_name, test_data in stats_tests.items():
                if isinstance(test_data, dict) and 'p_value' in test_data:
                    p_val = test_data['p_value']
                    sig = test_data.get('significant', p_val < 0.05)
                    sig_marker = self.fmt.CHECK if sig else self.fmt.CROSS
                    print(f"  {self.fmt.BULLET} {test_name}: p={p_val:.4e} [{sig_marker}]")
        
        print(f"\n  {self.fmt.ARROW} Total experiment time: {results.get('total_time_seconds', 0):.1f}s")
    
    def run_all_experiments(self, iterations: int = 500) -> dict:
        """
        Run all three experiments sequentially.
        
        Args:
            iterations: Number of iterations per experiment
            
        Returns:
            dict: Combined results from all experiments with raw output
        """
        print(self.fmt.header("ZT-AISDLC THESIS EXPERIMENT SUITE"))
        print(f"""
  {self.fmt.INFO} Master's Thesis: Zero-Trust AI SDLC for Federated Edge Systems
  
  {self.fmt.BULLET} Experiment A: Performance Overhead (RQ1)
  {self.fmt.BULLET} Experiment B: Federated Integrity (RQ2)  
  {self.fmt.BULLET} Experiment C: Threat Detection (RQ3)
  
  {self.fmt.BULLET} Iterations per experiment: {iterations}
  {self.fmt.BULLET} Statistical rigor: Mann-Whitney, Wilcoxon, McNemar's, Cohen's d
        """)
        
        print(self.fmt.section("Pre-flight Check"))
        if not self.check_services():
            print(f"\n  {self.fmt.CROSS} Cannot run experiments - services not ready")
            return {"error": "Services not ready"}
        
        start_time = time.perf_counter()
        
        # Run each experiment with progress indicator
        experiments = [
            ("a", "Performance Overhead", lambda: self.run_experiment_a(iterations=iterations)),
            ("b", "Federated Integrity", lambda: self.run_experiment_b(num_artifacts=iterations)),
            ("c", "Threat Detection", lambda: self.run_experiment_c(num_cases=iterations)),
        ]
        
        all_summaries = {}
        for i, (exp_id, exp_name, exp_fn) in enumerate(experiments, 1):
            print(f"\n{'━' * 70}")
            print(f"  [{i}/3] {exp_name}")
            print(f"{'━' * 70}")
            
            exp_summary = exp_fn()
            all_summaries[f"experiment_{exp_id}"] = exp_summary
        
        # Calculate total runtime
        elapsed_sec = int(round(time.perf_counter() - start_time))
        hours, rem = divmod(elapsed_sec, 3600)
        minutes, seconds = divmod(rem, 60)
        runtime_str = f"{hours}h {minutes}m {seconds}s"
        
        # Create combined summary
        combined_summary = {
            "timestamp": datetime.now().isoformat(),
            "version": "3.0.0",
            "iterations": iterations,
            "total_runtime_seconds": elapsed_sec,
            "total_runtime_formatted": runtime_str,
            "experiments": all_summaries
        }
        
        # Save combined summary
        self.result_manager.save_combined_summary(combined_summary)
        
        # Finalize the experimental run
        self.result_manager.finalize()
        
        # Print final summary
        self._print_final_summary(combined_summary, runtime_str)
        
        return combined_summary
    
    def _print_final_summary(self, results: dict, runtime: str):
        """Print comprehensive final summary of all experiments."""
        print(self.fmt.header("EXPERIMENT SUITE COMPLETE"))
        
        experiments = results.get("experiments", {})
        
        # Quick summary table
        print("\n  QUICK SUMMARY:")
        print("  " + "─" * 60)
        print(f"  {'Experiment':<25} {'Key Metric':<20} {'Result':>12}")
        print("  " + "─" * 60)
        
        # Experiment A summary
        exp_a = experiments.get("experiment_a", {})
        if exp_a:
            overhead = exp_a.get("overhead_analysis", {})
            zt_overhead = overhead.get("zt_vs_direct_percent", 0)
            print(f"  {'A: Performance':<25} {'ZT Overhead':^20} {zt_overhead:>+11.1f}%")
        
        # Experiment B summary
        exp_b = experiments.get("experiment_b", {})
        if exp_b:
            zt_stats = exp_b.get("framework_stats", {}).get("ZT-AISDLC", {})
            accuracy = zt_stats.get("accuracy", 0)
            print(f"  {'B: Integrity':<25} {'Detection Accuracy':^20} {accuracy:>11.1f}%")
        
        # Experiment C summary
        exp_c = experiments.get("experiment_c", {})
        if exp_c:
            zt_stats = exp_c.get("framework_stats", {}).get("ZT-AISDLC", {})
            recall = zt_stats.get("recall", 0)
            print(f"  {'C: Threat Detection':<25} {'Threat Recall':^20} {recall:>11.1f}%")
        
        print("  " + "─" * 60)
        
        print(f"""
  {self.fmt.CHECK} All experiments completed successfully
  {self.fmt.ARROW} Total runtime: {runtime}
  {self.fmt.ARROW} Results directory: {self.result_manager.run_dir}
  {self.fmt.ARROW} See RUN_SUMMARY.md for detailed output manifest
        """)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="ZT-AISDLC Thesis Experiment Runner (v2.2.0)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    %(prog)s --check-services     # Check Docker services
    %(prog)s --experiment a       # Run performance experiment
    %(prog)s --experiment b       # Run integrity experiment
    %(prog)s --experiment c       # Run threat detection experiment
    %(prog)s --all                # Run all experiments
    %(prog)s --all --iterations 100  # Run all with 100 iterations
    %(prog)s --all --verbose      # Run with detailed output
    %(prog)s --quick-test         # Run quick test with 50 iterations

Features (v2.2.0):
    - Raw output capture for reproducibility
    - Enhanced terminal formatting with tables
    - Statistical significance indicators
    - Confusion matrices for classification tasks
        """
    )
    
    parser.add_argument(
        '--check-services', 
        action='store_true',
        help='Check if Docker services are running'
    )
    parser.add_argument(
        '--experiment', '-e',
        choices=['a', 'b', 'c'],
        help='Run specific experiment (a=performance, b=integrity, c=threats)'
    )
    parser.add_argument(
        '--all', '-a',
        action='store_true',
        help='Run all experiments'
    )
    parser.add_argument(
        '--iterations', '-n',
        type=int,
        default=500,
        help='Number of iterations per experiment (default: 500 for thesis-grade statistical power)'
    )
    parser.add_argument(
        '--use-external-datasets',
        action='store_true',
        default=True,
        help='Use external academic datasets (garak, PromptInject, CodeSearchNet)'
    )
    parser.add_argument(
        '--quick-test',
        action='store_true',
        help='Run quick test with 50 iterations (for debugging)'
    )
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose output with additional details'
    )
    
    args = parser.parse_args()
    
    # Initialize runner with verbose mode
    runner = ExperimentRunner(verbose=args.verbose)
    fmt = OutputFormatter()
    
    if args.check_services:
        print(fmt.header("SERVICE HEALTH CHECK"))
        runner.check_services()
        return
    
    if args.all:
        iterations = 50 if args.quick_test else args.iterations
        runner.run_all_experiments(iterations=iterations)
        return
    
    if args.experiment:
        if not runner.check_services():
            print(f"\n  {fmt.CROSS} Services not ready. Run --check-services for details.")
            sys.exit(1)
        
        # Use quick test iterations if specified
        iterations = 50 if args.quick_test else args.iterations
        use_external = args.use_external_datasets
        
        start_time = time.perf_counter()
        if args.experiment == 'a':
            runner.run_experiment_a(iterations=iterations)
        elif args.experiment == 'b':
            runner.run_experiment_b(num_artifacts=iterations, use_external=use_external)
        elif args.experiment == 'c':
            runner.run_experiment_c(num_cases=iterations, use_external=use_external)

        elapsed_sec = int(round(time.perf_counter() - start_time))
        hours, rem = divmod(elapsed_sec, 3600)
        minutes, seconds = divmod(rem, 60)
        
        print(f"\n  {fmt.CHECK} Experiment {args.experiment.upper()} complete")
        print(f"  {fmt.ARROW} Runtime: {hours}h {minutes}m {seconds}s")
        return
    
    # Default: show help
    parser.print_help()


if __name__ == "__main__":
    main()
