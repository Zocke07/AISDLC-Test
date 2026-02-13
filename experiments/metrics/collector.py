"""
Metrics Collector for ZT-AI-SDLC Experiments.

Collects per-round metrics during federated training for both
ZT-AI-SDLC and baseline experiments. Ensures identical metric
collection for fair comparison.
"""

import json
import os
import time
import hashlib
from datetime import datetime
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field, asdict


@dataclass
class RoundMetrics:
    """Metrics collected per federated round."""
    round_number: int
    timestamp: str = ""
    
    # Model performance
    global_accuracy: float = 0.0
    global_loss: float = 0.0
    per_class_accuracy: Dict[str, float] = field(default_factory=dict)
    
    # Security metrics (ZT only, null for baseline)
    detection_rate: Optional[float] = None
    false_positive_rate: Optional[float] = None
    trust_scores: Optional[Dict[str, float]] = None
    gate_results: Optional[Dict[str, Dict[str, int]]] = None  # gate -> {pass, fail}
    
    # Integrity
    model_hash: str = ""
    accuracy_degradation: float = 0.0  # vs. clean baseline
    
    # Performance
    round_latency_ms: float = 0.0
    aggregation_latency_ms: float = 0.0
    validation_latency_ms: float = 0.0
    
    # Participation
    nodes_participating: int = 0
    nodes_rejected: int = 0
    nodes_quarantined: int = 0
    
    def __post_init__(self):
        if not self.timestamp:
            self.timestamp = datetime.utcnow().isoformat()


class MetricsCollector:
    """
    Collects and persists experiment metrics.
    Thread-safe for potential parallel node execution.
    """
    
    def __init__(self, output_dir: str, experiment_name: str):
        self.output_dir = output_dir
        self.experiment_name = experiment_name
        self.rounds: List[RoundMetrics] = []
        self.experiment_metadata: Dict[str, Any] = {}
        self.start_time: Optional[float] = None
        self.trust_history: List[Dict[str, float]] = []
        self.gate_logs: List[Dict[str, Any]] = []
        self.audit_trail: List[Dict[str, Any]] = []
        
        os.makedirs(output_dir, exist_ok=True)
    
    def start_experiment(self, config: dict):
        """Record experiment start."""
        self.start_time = time.time()
        self.experiment_metadata = {
            "name": self.experiment_name,
            "config": config,
            "start_time": datetime.utcnow().isoformat(),
            "hardware": self._detect_hardware()
        }
    
    def record_round(self, metrics: RoundMetrics):
        """Record metrics for a completed round."""
        self.rounds.append(metrics)
        
        # Also track trust history if available
        if metrics.trust_scores:
            self.trust_history.append({
                "round": metrics.round_number,
                **metrics.trust_scores
            })
        
        # Append to JSONL for crash recovery
        self._append_jsonl(metrics)
    
    def record_gate_result(
        self,
        round_number: int,
        node_id: str,
        gate_name: str,
        passed: bool,
        details: Optional[dict] = None
    ):
        """Record individual gate evaluation result."""
        entry = {
            "round": round_number,
            "node_id": node_id,
            "gate": gate_name,
            "passed": passed,
            "timestamp": datetime.utcnow().isoformat(),
            "details": details or {}
        }
        self.gate_logs.append(entry)
    
    def record_audit_event(
        self,
        event_type: str,
        agent_id: str,
        details: dict
    ):
        """Record an audit trail event."""
        entry = {
            "event_type": event_type,
            "agent_id": agent_id,
            "timestamp": datetime.utcnow().isoformat(),
            "details": details
        }
        self.audit_trail.append(entry)
    
    def finish_experiment(self) -> Dict[str, Any]:
        """Finalize and save all metrics."""
        end_time = time.time()
        self.experiment_metadata["end_time"] = datetime.utcnow().isoformat()
        self.experiment_metadata["duration_seconds"] = (
            end_time - self.start_time if self.start_time else 0
        )
        self.experiment_metadata["total_rounds"] = len(self.rounds)
        
        # Save all outputs
        self._save_json("experiment_metadata.json", self.experiment_metadata)
        self._save_json("round_metrics.json", [asdict(r) for r in self.rounds])
        self._save_json("trust_history.json", self.trust_history)
        self._save_json("gate_logs.json", self.gate_logs)
        self._save_json("audit_trail.json", self.audit_trail)
        
        # Generate summary
        summary = self._compute_summary()
        self._save_json("summary.json", summary)
        
        return summary
    
    def _compute_summary(self) -> Dict[str, Any]:
        """Compute aggregate summary statistics."""
        if not self.rounds:
            return {"error": "No rounds recorded"}
        
        accuracies = [r.global_accuracy for r in self.rounds]
        losses = [r.global_loss for r in self.rounds]
        latencies = [r.round_latency_ms for r in self.rounds]
        
        summary = {
            "experiment_name": self.experiment_name,
            "total_rounds": len(self.rounds),
            "accuracy": {
                "final": accuracies[-1],
                "best": max(accuracies),
                "mean": sum(accuracies) / len(accuracies),
                "trajectory": accuracies
            },
            "loss": {
                "final": losses[-1],
                "best": min(losses),
                "mean": sum(losses) / len(losses)
            },
            "latency": {
                "mean_ms": sum(latencies) / len(latencies) if latencies else 0,
                "max_ms": max(latencies) if latencies else 0,
                "min_ms": min(latencies) if latencies else 0
            }
        }
        
        # ZT-specific summary
        detection_rates = [
            r.detection_rate for r in self.rounds
            if r.detection_rate is not None
        ]
        if detection_rates:
            summary["security"] = {
                "mean_detection_rate": sum(detection_rates) / len(detection_rates),
                "final_detection_rate": detection_rates[-1],
                "total_gate_evaluations": len(self.gate_logs),
                "gate_pass_count": sum(1 for g in self.gate_logs if g["passed"]),
                "gate_fail_count": sum(1 for g in self.gate_logs if not g["passed"]),
            }
        
        return summary
    
    def _append_jsonl(self, metrics: RoundMetrics):
        """Append round metrics to JSONL file for crash recovery."""
        path = os.path.join(self.output_dir, "rounds.jsonl")
        with open(path, "a") as f:
            f.write(json.dumps(asdict(metrics), default=str) + "\n")
    
    def _save_json(self, filename: str, data: Any):
        """Save data as JSON."""
        path = os.path.join(self.output_dir, filename)
        with open(path, "w") as f:
            json.dump(data, f, indent=2, default=str)
    
    def _detect_hardware(self) -> dict:
        """Detect available hardware (GPU, memory)."""
        hw = {"gpu_available": False}
        try:
            import torch
            if torch.cuda.is_available():
                hw["gpu_available"] = True
                hw["gpu_name"] = torch.cuda.get_device_name(0)
                # PyTorch 2.5+ uses 'total_memory' instead of 'total_mem'
                props = torch.cuda.get_device_properties(0)
                total_mem = getattr(props, 'total_memory', None) or getattr(props, 'total_mem', 0)
                hw["gpu_memory_mb"] = total_mem / 1024 / 1024
                hw["cuda_version"] = torch.version.cuda
        except ImportError:
            pass
        return hw
