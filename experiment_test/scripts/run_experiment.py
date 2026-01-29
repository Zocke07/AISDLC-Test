#!/usr/bin/env python3
"""
ZT-AISDLC Experiment Prototype - Main Runner
============================================
Run the complete experiment pipeline end-to-end.

This script orchestrates:
1. Configuration loading
2. Data loading/generation
3. Model training (optional)
4. Running experiments A, B, C
5. Saving results

Usage:
    python scripts/run_experiment.py                      # Run all with defaults
    python scripts/run_experiment.py --config config.yaml # Custom config
    python scripts/run_experiment.py --experiment a       # Run specific experiment
    python scripts/run_experiment.py --verbose           # Verbose output
    python scripts/run_experiment.py --skip-training     # Skip model training
"""

import os
import sys
import json
import argparse
import time
from pathlib import Path
from datetime import datetime, timezone
from typing import Dict, Any, List, Optional

import yaml

# Add parent directory to path for imports
SCRIPT_DIR = Path(__file__).parent.absolute()
PROJECT_DIR = SCRIPT_DIR.parent
sys.path.insert(0, str(PROJECT_DIR))

from data.data_loader import (
    DataConfig, load_data, create_dataloaders
)
from models.zt_model import (
    ModelConfig, get_device, create_model, Trainer
)
from experiments.experiment_a import ExperimentA, ExperimentAConfig
from experiments.experiment_b import ExperimentB, ExperimentBConfig
from experiments.experiment_c import ExperimentC, ExperimentCConfig


def load_config(config_path: str) -> Dict[str, Any]:
    """Load configuration from YAML file."""
    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def setup_output_directory(results_dir: str) -> Path:
    """Create output directory if it doesn't exist."""
    output_path = PROJECT_DIR / results_dir
    output_path.mkdir(parents=True, exist_ok=True)
    return output_path


def save_results(results: Dict[str, Any], output_dir: Path, filename: str, format: str = "both"):
    """Save experiment results to file."""
    base_path = output_dir / filename
    
    if format in ["json", "both"]:
        json_path = base_path.with_suffix(".json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, default=str)
        print(f"Saved results to {json_path}")
    
    if format in ["csv", "both"] and "raw_results" in results:
        import csv
        csv_path = base_path.with_suffix(".csv")
        
        raw_results = results["raw_results"]
        if raw_results:
            with open(csv_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=raw_results[0].keys())
                writer.writeheader()
                writer.writerows(raw_results)
            print(f"Saved CSV to {csv_path}")


def print_banner():
    """Print experiment banner."""
    print("\n" + "="*70)
    print("  ZT-AISDLC EXPERIMENT PROTOTYPE")
    print("  Lightweight Pipeline Validation")
    print("="*70)
    print(f"  Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*70 + "\n")


def print_config_summary(config: Dict[str, Any]):
    """Print configuration summary."""
    print("\n" + "-"*50)
    print("CONFIGURATION SUMMARY")
    print("-"*50)
    print(f"  Experiment Name: {config.get('experiment', {}).get('name', 'unknown')}")
    print(f"  Data Samples: {config.get('data', {}).get('num_samples', 'N/A')}")
    print(f"  Synthetic Data: {config.get('data', {}).get('synthetic', True)}")
    print(f"  Model Architecture: {config.get('model', {}).get('architecture', 'simple')}")
    print(f"  Hidden Size: {config.get('model', {}).get('hidden_size', 128)}")
    print(f"  Batch Size: {config.get('training', {}).get('batch_size', 8)}")
    print(f"  Epochs: {config.get('training', {}).get('num_epochs', 3)}")
    print(f"  GPU: {config.get('model', {}).get('use_gpu', 'auto')}")
    print("-"*50 + "\n")


def run_training(
    config: Dict[str, Any],
    train_loader,
    val_loader,
    device,
    verbose: bool = True
) -> Dict[str, Any]:
    """Run model training."""
    print("\n" + "="*70)
    print("MODEL TRAINING")
    print("="*70)
    
    # Create model config
    model_config = ModelConfig(
        architecture=config["model"]["architecture"],
        hidden_size=config["model"]["hidden_size"],
        num_layers=config["model"]["num_layers"],
        num_heads=config["model"]["num_heads"],
        dropout=config["model"]["dropout"],
        vocab_size=config["model"]["vocab_size"],
        max_seq_length=config["model"]["max_seq_length"],
        use_gpu=config["model"]["use_gpu"],
        use_amp=config["model"]["use_amp"],
    )
    
    # Create model
    model = create_model(model_config, device)
    
    # Create trainer
    trainer = Trainer(
        model=model,
        device=device,
        learning_rate=config["training"]["learning_rate"],
        weight_decay=config["training"]["weight_decay"],
        use_amp=model_config.use_amp,
        gradient_accumulation=config["training"]["gradient_accumulation"],
        early_stopping_patience=config["training"]["early_stopping_patience"],
    )
    
    # Train
    training_results = trainer.train(
        train_loader=train_loader,
        val_loader=val_loader,
        num_epochs=config["training"]["num_epochs"],
        verbose=verbose,
    )
    
    print(f"\nTraining completed in {training_results['total_time_seconds']:.1f}s")
    print(f"Final validation accuracy: {training_results['final_val_accuracy']*100:.1f}%")
    
    return training_results


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Run ZT-AISDLC experiment prototype"
    )
    parser.add_argument(
        "--config", "-c",
        type=str,
        default=str(PROJECT_DIR / "configs" / "config.yaml"),
        help="Path to configuration file"
    )
    parser.add_argument(
        "--experiment", "-e",
        type=str,
        choices=["a", "b", "c", "all"],
        default="all",
        help="Which experiment to run (a, b, c, or all)"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose output"
    )
    parser.add_argument(
        "--skip-training",
        action="store_true",
        help="Skip model training phase"
    )
    parser.add_argument(
        "--output-dir", "-o",
        type=str,
        default=None,
        help="Override output directory"
    )
    
    args = parser.parse_args()
    
    # Print banner
    print_banner()
    
    # Load configuration
    print(f"Loading configuration from: {args.config}")
    config = load_config(args.config)
    
    # Print config summary
    print_config_summary(config)
    
    # Setup output directory
    output_dir = setup_output_directory(
        args.output_dir or config.get("output", {}).get("results_dir", "results")
    )
    print(f"Results will be saved to: {output_dir}")
    
    # Set random seed for reproducibility
    seed = config.get("experiment", {}).get("seed", 42)
    import random
    import torch
    random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed(seed)
    print(f"Random seed set to: {seed}")
    
    # Setup device
    device = get_device(config["model"]["use_gpu"])
    
    # Load/generate data
    print("\n" + "="*70)
    print("DATA LOADING")
    print("="*70)
    
    data_config = DataConfig(
        num_samples=config["data"]["num_samples"],
        synthetic=config["data"]["synthetic"],
        real_data_path=config["data"].get("real_data_path", ""),
        train_ratio=config["data"]["train_ratio"],
        val_ratio=config["data"]["val_ratio"],
        test_ratio=config["data"]["test_ratio"],
        num_threat_cases=config["data"]["num_threat_cases"],
        num_integrity_files=config["data"]["num_integrity_files"],
        seed=seed,
    )
    
    vuln_samples, threat_cases, integrity_files = load_data(data_config)
    
    print(f"\nLoaded data:")
    print(f"  Vulnerability samples: {len(vuln_samples)}")
    print(f"  Threat test cases: {len(threat_cases)}")
    print(f"  Integrity test files: {len(integrity_files)}")
    
    # Create dataloaders
    train_loader, val_loader, test_loader = create_dataloaders(
        samples=vuln_samples,
        config=data_config,
        batch_size=config["training"]["batch_size"],
        max_seq_length=config["model"]["max_seq_length"],
    )
    
    # Training phase (optional)
    training_results = None
    if not args.skip_training:
        training_results = run_training(
            config=config,
            train_loader=train_loader,
            val_loader=val_loader,
            device=device,
            verbose=args.verbose,
        )
        
        # Save training results
        save_results(
            training_results,
            output_dir,
            "training_results",
            config.get("output", {}).get("format", "both")
        )
    else:
        print("\nSkipping training phase (--skip-training flag)")
    
    # Determine which experiments to run
    experiments_to_run = config.get("experiment", {}).get("run_experiments", ["all"])
    if args.experiment != "all":
        experiments_to_run = [args.experiment]
    elif "all" in experiments_to_run:
        experiments_to_run = ["a", "b", "c"]
    
    # Results storage
    all_results = {
        "experiment_name": config.get("experiment", {}).get("name", "prototype"),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "config_summary": {
            "data_samples": config["data"]["num_samples"],
            "synthetic": config["data"]["synthetic"],
            "model_architecture": config["model"]["architecture"],
            "batch_size": config["training"]["batch_size"],
            "epochs": config["training"]["num_epochs"],
        },
        "device": str(device),
        "experiments": {},
    }
    
    # Run Experiment A
    if "a" in experiments_to_run:
        exp_a_config = ExperimentAConfig(
            num_requests=config["experiment_a"]["num_requests"],
            concurrent_requests=config["experiment_a"]["concurrent_requests"],
            simulate_network_latency=config["experiment_a"]["simulate_network_latency"],
            latency_range=config["experiment_a"]["latency_range"],
            use_real_services=config["experiment_a"]["use_real_services"],
            zt_gateway_url=config["experiment_a"]["zt_gateway_url"],
        )
        
        experiment_a = ExperimentA(exp_a_config)
        results_a = experiment_a.run()
        
        all_results["experiments"]["A"] = results_a
        save_results(
            results_a,
            output_dir,
            "experiment_a_results",
            config.get("output", {}).get("format", "both")
        )
    
    # Run Experiment B
    if "b" in experiments_to_run:
        exp_b_config = ExperimentBConfig(
            num_artifacts=config["experiment_b"]["num_artifacts"],
            tamper_ratio=config["experiment_b"]["tamper_ratio"],
            tamper_types=config["experiment_b"]["tamper_types"],
            num_simulated_nodes=config["experiment_b"]["num_simulated_nodes"],
        )
        
        experiment_b = ExperimentB(exp_b_config, integrity_files)
        results_b = experiment_b.run()
        
        all_results["experiments"]["B"] = results_b
        save_results(
            results_b,
            output_dir,
            "experiment_b_results",
            config.get("output", {}).get("format", "both")
        )
    
    # Run Experiment C
    if "c" in experiments_to_run:
        exp_c_config = ExperimentCConfig(
            num_test_cases=config["experiment_c"]["num_test_cases"],
            include_benign_tests=config["experiment_c"]["include_benign_tests"],
            benign_ratio=config["experiment_c"]["benign_ratio"],
            threat_categories=config["experiment_c"]["threat_categories"],
        )
        
        experiment_c = ExperimentC(exp_c_config, threat_cases)
        results_c = experiment_c.run()
        
        all_results["experiments"]["C"] = results_c
        save_results(
            results_c,
            output_dir,
            "experiment_c_results",
            config.get("output", {}).get("format", "both")
        )
    
    # Generate summary report
    if config.get("output", {}).get("generate_summary", True):
        print("\n" + "="*70)
        print("GENERATING SUMMARY REPORT")
        print("="*70)
        
        # Add training results if available
        if training_results:
            all_results["training"] = {
                "total_time_seconds": training_results["total_time_seconds"],
                "epochs_completed": training_results["epochs_completed"],
                "final_val_accuracy": training_results["final_val_accuracy"],
                "best_val_loss": training_results["best_val_loss"],
            }
        
        # Save combined summary
        save_results(
            all_results,
            output_dir,
            "summary_report",
            "json"
        )
    
    # Final summary
    print("\n" + "="*70)
    print("EXPERIMENT COMPLETE")
    print("="*70)
    print(f"  Experiments run: {', '.join(experiments_to_run)}")
    print(f"  Results saved to: {output_dir}")
    print(f"  End time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*70 + "\n")
    
    # Quick results summary
    if "A" in all_results["experiments"]:
        exp_a = all_results["experiments"]["A"]
        print("Experiment A (Performance):")
        print(f"  ZT-AISDLC avg latency: {exp_a['framework_stats']['ZT-AISDLC']['avg_latency_ms']:.2f} ms")
        print(f"  Overhead vs NIST: +{exp_a['overhead_analysis']['zt_vs_nist_overhead_percent']:.1f}%")
    
    if "B" in all_results["experiments"]:
        exp_b = all_results["experiments"]["B"]
        print("\nExperiment B (Integrity):")
        print(f"  ZT-AISDLC F1 Score: {exp_b['framework_stats']['ZT-AISDLC']['f1_score']:.3f}")
        print(f"  Detection Rate: {exp_b['framework_stats']['ZT-AISDLC']['detection_rate']*100:.1f}%")
    
    if "C" in all_results["experiments"]:
        exp_c = all_results["experiments"]["C"]
        print("\nExperiment C (Threats):")
        print(f"  ZT-AISDLC F1 Score: {exp_c['framework_stats']['ZT-AISDLC']['f1_score']:.3f}")
        print(f"  Detection Rate: {exp_c['framework_stats']['ZT-AISDLC']['detection_rate']*100:.1f}%")
    
    print("\n✓ All experiments completed successfully!")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
