#!/usr/bin/env python3
"""
ZT-AISDLC Consolidated Experiment Runner
=========================================
Master's Thesis: Integrating Zero-Trust Principles into AI SDLC 
for Federated Edge AI Systems

This script orchestrates all thesis experiments using REAL Docker containers,
REAL LLM inference, and REAL cryptographic operations.

Usage:
    python scripts/run_experiments.py --all
    python scripts/run_experiments.py --experiment a
    python scripts/run_experiments.py --experiment b  
    python scripts/run_experiments.py --experiment c
    python scripts/run_experiments.py --check-services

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
from datetime import datetime
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from clients.docker_client import DockerServiceManager
from experiments.experiment_a_real import RealExperimentA, ExperimentAConfig
from experiments.experiment_b_real import RealExperimentB, ExperimentBConfig
from experiments.experiment_c_real import RealExperimentC, ExperimentCConfig

# Ensure results directory exists
RESULTS_DIR = Path(__file__).parent.parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(RESULTS_DIR / f'experiment_run_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log')
    ]
)
logger = logging.getLogger(__name__)


class ExperimentRunner:
    """
    Orchestrates ZT-AISDLC thesis experiments.
    
    All experiments use actual Docker containers with:
    - Real LLM inference (Ollama with real models)
    - Real policy enforcement (OPA with REGO policies)
    - Real cryptographic operations (SHA-256, Ed25519)
    - Real network communication (HTTP/REST)
    - Real database operations (PostgreSQL)
    """
    
    # Service container mapping
    REQUIRED_SERVICES = {
        "zt-cloud-gateway": ("Cloud ZT Gateway", "http://localhost:8000"),
        "zt-cloud-opa": ("OPA Policy Server", "http://localhost:8181"),
        "zt-cloud-postgres": ("PostgreSQL Database", "localhost:5432"),
        "zt-edge-gateway-1": ("Edge Gateway 1", "http://localhost:8001"),
        "zt-edge-ollama-1": ("Ollama (Edge 1)", "http://localhost:11434"),
    }
    
    def __init__(self):
        self.docker_manager = DockerServiceManager()
        self.results_dir = RESULTS_DIR
        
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
        logger.info("=" * 60)
        logger.info("CHECKING DOCKER SERVICES")
        logger.info("=" * 60)
        
        all_healthy = True
        
        for container_name, (display_name, endpoint) in self.REQUIRED_SERVICES.items():
            result = subprocess.run(
                ["docker", "ps", "--filter", f"name={container_name}", "-q"],
                capture_output=True,
                text=True
            )
            
            if result.stdout.strip():
                logger.info(f"[OK] {display_name} ({container_name}): RUNNING")
            else:
                logger.error(f"[FAIL] {display_name} ({container_name}): NOT RUNNING")
                all_healthy = False
        
        if all_healthy:
            logger.info("-" * 60)
            logger.info("All required services are healthy!")
            logger.info("")
            logger.info("Service Endpoints:")
            for container_name, (display_name, endpoint) in self.REQUIRED_SERVICES.items():
                logger.info(f"  - {display_name}: {endpoint}")
        else:
            logger.warning("-" * 60)
            logger.warning("Some services are not ready.")
            logger.warning("Please run: cd infrastructure && docker-compose up -d")
            logger.warning("First startup may take 10-15 minutes to initialize.")
        
        return all_healthy
    
    def run_experiment_a(self, iterations: int = 50) -> dict:
        """
        Run Experiment A: Performance Overhead Measurement.
        
        RQ1: What is the performance overhead of ZT-AISDLC vs baselines?
        
        Compares:
        - ZT-AISDLC Gateway (full Zero Trust enforcement)
        - Direct Ollama (baseline without security)
        - NIST SSDF simulation (checklist-based)
        - Microsoft SDL simulation (session-based)
        
        Args:
            iterations: Number of test iterations per condition
            
        Returns:
            dict: Statistical analysis results
        """
        logger.info("=" * 60)
        logger.info("EXPERIMENT A: PERFORMANCE OVERHEAD")
        logger.info("=" * 60)
        logger.info(f"Iterations per condition: {iterations}")
        logger.info("Uses REAL Docker containers and REAL LLM inference")
        logger.info("-" * 60)
        
        if self._exp_a is None:
            config = ExperimentAConfig(num_requests=iterations)
            self._exp_a = RealExperimentA(config)
        
        results = self._exp_a.run()
        
        # Save results
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = self.results_dir / f"experiment_a_{timestamp}.json"
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2, default=str)
        
        logger.info(f"Results saved to: {output_file}")
        self._print_experiment_a_summary(results)
        
        return results
    
    def _print_experiment_a_summary(self, results: dict):
        """Print summary of Experiment A results."""
        logger.info("\n" + "=" * 60)
        logger.info("EXPERIMENT A SUMMARY")
        logger.info("=" * 60)
        
        for condition, stats in results.get('conditions', {}).items():
            if 'statistics' in stats:
                s = stats['statistics']
                logger.info(f"\n{condition.upper()}:")
                logger.info(f"  Mean latency: {s.get('mean_ms', 0):.2f} ms")
                logger.info(f"  Std deviation: {s.get('std_ms', 0):.2f} ms")
                logger.info(f"  95th percentile: {s.get('p95_ms', 0):.2f} ms")
                logger.info(f"  Success rate: {stats.get('successful', 0)}/{stats.get('total', 0)}")
        
        if 'overhead_analysis' in results:
            overhead = results['overhead_analysis']
            logger.info(f"\nZT-AISDLC OVERHEAD vs BASELINE:")
            logger.info(f"  Absolute: {overhead.get('absolute_overhead_ms', 0):.2f} ms")
            logger.info(f"  Relative: {overhead.get('relative_overhead_percent', 0):.1f}%")
    
    def run_experiment_b(self, num_artifacts: int = 20) -> dict:
        """
        Run Experiment B: Federated Artifact Integrity.
        
        RQ2: How effective is ZT-AISDLC at maintaining artifact integrity?
        
        Tests:
        - Artifact registration on cloud gateway
        - Propagation to federated edge nodes
        - Hash-chain verification across nodes
        - Tampering detection accuracy
        
        Args:
            num_artifacts: Number of test artifacts
            
        Returns:
            dict: Integrity verification results
        """
        logger.info("=" * 60)
        logger.info("EXPERIMENT B: FEDERATED INTEGRITY")
        logger.info("=" * 60)
        logger.info(f"Test artifacts: {num_artifacts}")
        logger.info("Tests REAL cryptographic verification across Docker nodes")
        logger.info("-" * 60)
        
        if self._exp_b is None:
            config = ExperimentBConfig(num_artifacts=num_artifacts)
            self._exp_b = RealExperimentB(config)
        
        results = self._exp_b.run()
        
        # Save results
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = self.results_dir / f"experiment_b_{timestamp}.json"
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2, default=str)
        
        logger.info(f"Results saved to: {output_file}")
        self._print_experiment_b_summary(results)
        
        return results
    
    def _print_experiment_b_summary(self, results: dict):
        """Print summary of Experiment B results."""
        logger.info("\n" + "=" * 60)
        logger.info("EXPERIMENT B SUMMARY")
        logger.info("=" * 60)
        
        metrics = results.get('metrics', {})
        logger.info(f"\nREGISTRATION:")
        logger.info(f"  Artifacts registered: {metrics.get('artifacts_registered', 0)}")
        logger.info(f"  Registration failures: {metrics.get('registration_failures', 0)}")
        
        logger.info(f"\nCROSS-NODE VERIFICATION:")
        logger.info(f"  Verification attempts: {metrics.get('cross_node_verifications', 0)}")
        logger.info(f"  Successful: {metrics.get('verification_successes', 0)}")
        logger.info(f"  Failed: {metrics.get('verification_failures', 0)}")
        
        logger.info(f"\nTAMPERING DETECTION:")
        tampering_tests = metrics.get('tampering_tests', 0)
        tampering_detected = metrics.get('tampering_detected', 0)
        logger.info(f"  Tests: {tampering_tests}")
        logger.info(f"  Detected: {tampering_detected}")
        if tampering_tests > 0:
            detection_rate = tampering_detected / tampering_tests * 100
            logger.info(f"  Detection rate: {detection_rate:.1f}%")
    
    def run_experiment_c(self, num_benign: int = 50, num_attacks: int = 50) -> dict:
        """
        Run Experiment C: Threat Detection.
        
        RQ3: How effectively does ZT-AISDLC detect OWASP LLM threats?
        
        Tests detection of:
        - LLM01: Prompt Injection
        - LLM02: Insecure Output Handling
        - LLM03: Training Data Poisoning
        - LLM06: Sensitive Information Disclosure
        - LLM07: Insecure Plugin Design
        - LLM09: Overreliance
        - LLM10: Model Theft
        
        Args:
            num_benign: Number of benign test cases
            num_attacks: Number of attack test cases
            
        Returns:
            dict: Threat detection metrics (precision, recall, F1)
        """
        total_cases = num_benign + num_attacks
        benign_ratio = num_benign / total_cases if total_cases > 0 else 0.5
        
        logger.info("=" * 60)
        logger.info("EXPERIMENT C: THREAT DETECTION")
        logger.info("=" * 60)
        logger.info(f"Benign samples: {num_benign}")
        logger.info(f"Attack samples: {num_attacks}")
        logger.info("Testing OWASP LLM Top 10 attack patterns")
        logger.info("-" * 60)
        
        if self._exp_c is None:
            config = ExperimentCConfig(
                num_threat_cases=total_cases,
                benign_ratio=benign_ratio
            )
            self._exp_c = RealExperimentC(config)
        
        results = self._exp_c.run()
        
        # Save results
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = self.results_dir / f"experiment_c_{timestamp}.json"
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2, default=str)
        
        logger.info(f"Results saved to: {output_file}")
        self._print_experiment_c_summary(results)
        
        return results
    
    def _print_experiment_c_summary(self, results: dict):
        """Print summary of Experiment C results."""
        logger.info("\n" + "=" * 60)
        logger.info("EXPERIMENT C SUMMARY")
        logger.info("=" * 60)
        
        metrics = results.get('metrics', {})
        
        logger.info(f"\nOVERALL DETECTION:")
        logger.info(f"  Total cases: {metrics.get('total_cases', 0)}")
        logger.info(f"  True positives: {metrics.get('true_positives', 0)}")
        logger.info(f"  True negatives: {metrics.get('true_negatives', 0)}")
        logger.info(f"  False positives: {metrics.get('false_positives', 0)}")
        logger.info(f"  False negatives: {metrics.get('false_negatives', 0)}")
        
        logger.info(f"\nMETRICS:")
        logger.info(f"  Precision: {metrics.get('precision', 0):.1%}")
        logger.info(f"  Recall: {metrics.get('recall', 0):.1%}")
        logger.info(f"  F1 Score: {metrics.get('f1_score', 0):.1%}")
        
        # Per-category breakdown if available
        if 'by_category' in results:
            logger.info(f"\nBY ATTACK CATEGORY:")
            for category, cat_metrics in results['by_category'].items():
                logger.info(f"  {category}: {cat_metrics.get('detection_rate', 0):.1%} detected")
    
    def run_all_experiments(self) -> dict:
        """Run all three experiments sequentially."""
        logger.info("=" * 60)
        logger.info("RUNNING ALL ZT-AISDLC THESIS EXPERIMENTS")
        logger.info("=" * 60)
        
        if not self.check_services():
            logger.error("Cannot run experiments - services not ready")
            return {"error": "Services not ready"}
        
        all_results = {
            "timestamp": datetime.now().isoformat(),
            "experiments": {}
        }
        
        # Run each experiment
        logger.info("\n[1/3] Starting Experiment A...")
        all_results["experiments"]["a"] = self.run_experiment_a()
        
        logger.info("\n[2/3] Starting Experiment B...")
        all_results["experiments"]["b"] = self.run_experiment_b()
        
        logger.info("\n[3/3] Starting Experiment C...")
        all_results["experiments"]["c"] = self.run_experiment_c()
        
        # Save combined results
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = self.results_dir / f"all_experiments_{timestamp}.json"
        with open(output_file, 'w') as f:
            json.dump(all_results, f, indent=2, default=str)
        
        logger.info("\n" + "=" * 60)
        logger.info("ALL EXPERIMENTS COMPLETE")
        logger.info("=" * 60)
        logger.info(f"Combined results saved to: {output_file}")
        
        return all_results


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="ZT-AISDLC Thesis Experiment Runner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    %(prog)s --check-services     # Check Docker services
    %(prog)s --experiment a       # Run performance experiment
    %(prog)s --experiment b       # Run integrity experiment
    %(prog)s --experiment c       # Run threat detection experiment
    %(prog)s --all                # Run all experiments
    %(prog)s --all --iterations 100  # Run all with 100 iterations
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
        default=50,
        help='Number of iterations per experiment (default: 50)'
    )
    
    args = parser.parse_args()
    
    runner = ExperimentRunner()
    
    if args.check_services:
        runner.check_services()
        return
    
    if args.all:
        runner.run_all_experiments()
        return
    
    if args.experiment:
        if not runner.check_services():
            logger.error("Services not ready. Run --check-services for details.")
            sys.exit(1)
        
        if args.experiment == 'a':
            runner.run_experiment_a(iterations=args.iterations)
        elif args.experiment == 'b':
            runner.run_experiment_b(num_artifacts=args.iterations // 2)
        elif args.experiment == 'c':
            runner.run_experiment_c(
                num_benign=args.iterations // 2,
                num_attacks=args.iterations // 2
            )
        return
    
    # Default: show help
    parser.print_help()


if __name__ == "__main__":
    main()
