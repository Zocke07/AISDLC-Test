"""
ZT-AISDLC Metrics Collector
============================
Prometheus-compatible metrics for performance analysis.
"""

import time
from collections import defaultdict
from typing import Dict, List, Any
from dataclasses import dataclass, field
from prometheus_client import Counter, Histogram, Gauge
import structlog

logger = structlog.get_logger()


# Prometheus metrics
REQUEST_COUNT = Counter(
    'zt_aisdlc_requests_total',
    'Total requests processed',
    ['node_id', 'endpoint', 'status']
)

REQUEST_LATENCY = Histogram(
    'zt_aisdlc_request_latency_ms',
    'Request latency in milliseconds',
    ['node_id', 'endpoint'],
    buckets=[5, 10, 25, 50, 100, 250, 500, 1000, 2500, 5000]
)

POLICY_EVALUATION_LATENCY = Histogram(
    'zt_aisdlc_policy_latency_ms',
    'Policy evaluation latency in milliseconds',
    ['node_id'],
    buckets=[1, 2, 5, 10, 25, 50, 100]
)

CODE_GENERATION_LATENCY = Histogram(
    'zt_aisdlc_codegen_latency_ms',
    'Code generation latency in milliseconds',
    ['node_id', 'model'],
    buckets=[100, 500, 1000, 2500, 5000, 10000, 25000]
)

TRUST_SCORE = Gauge(
    'zt_aisdlc_trust_score',
    'Current trust score',
    ['node_id', 'subject_id']
)

CHAIN_LENGTH = Gauge(
    'zt_aisdlc_hash_chain_length',
    'Current hash chain length',
    ['node_id']
)


@dataclass
class LatencyRecord:
    """Record for tracking latency statistics."""
    values: List[float] = field(default_factory=list)
    
    def add(self, value: float):
        self.values.append(value)
    
    @property
    def count(self) -> int:
        return len(self.values)
    
    @property
    def mean(self) -> float:
        return sum(self.values) / len(self.values) if self.values else 0.0
    
    @property
    def min(self) -> float:
        return min(self.values) if self.values else 0.0
    
    @property
    def max(self) -> float:
        return max(self.values) if self.values else 0.0
    
    @property
    def p50(self) -> float:
        if not self.values:
            return 0.0
        sorted_values = sorted(self.values)
        idx = len(sorted_values) // 2
        return sorted_values[idx]
    
    @property
    def p95(self) -> float:
        if not self.values:
            return 0.0
        sorted_values = sorted(self.values)
        idx = int(len(sorted_values) * 0.95)
        return sorted_values[min(idx, len(sorted_values) - 1)]
    
    @property
    def p99(self) -> float:
        if not self.values:
            return 0.0
        sorted_values = sorted(self.values)
        idx = int(len(sorted_values) * 0.99)
        return sorted_values[min(idx, len(sorted_values) - 1)]


class MetricsCollector:
    """
    Collects and aggregates metrics for thesis experiments.
    Provides detailed statistics for performance analysis.
    """
    
    def __init__(self, node_id: str):
        self.node_id = node_id
        self._policy_latencies = LatencyRecord()
        self._codegen_latencies = LatencyRecord()
        self._total_latencies = LatencyRecord()
        self._request_counts: Dict[str, int] = defaultdict(int)
        self._model_latencies: Dict[str, LatencyRecord] = defaultdict(LatencyRecord)
        self._start_time = time.time()
        
        logger.info("Metrics collector initialized", node_id=node_id)
    
    def record_request(self, endpoint: str, latency_ms: float, status: str = "success"):
        """Record a request metric."""
        REQUEST_COUNT.labels(
            node_id=self.node_id,
            endpoint=endpoint,
            status=status
        ).inc()
        
        REQUEST_LATENCY.labels(
            node_id=self.node_id,
            endpoint=endpoint
        ).observe(latency_ms)
        
        self._total_latencies.add(latency_ms)
        self._request_counts[endpoint] += 1
    
    def record_policy_evaluation(self, latency_ms: float, allowed: bool):
        """Record policy evaluation metrics."""
        POLICY_EVALUATION_LATENCY.labels(
            node_id=self.node_id
        ).observe(latency_ms)
        
        self._policy_latencies.add(latency_ms)
        self._request_counts["policy_allowed" if allowed else "policy_denied"] += 1
    
    def record_code_generation(
        self,
        generation_time_ms: float,
        total_time_ms: float,
        model: str
    ):
        """Record code generation metrics."""
        CODE_GENERATION_LATENCY.labels(
            node_id=self.node_id,
            model=model
        ).observe(generation_time_ms)
        
        self._codegen_latencies.add(generation_time_ms)
        self._model_latencies[model].add(generation_time_ms)
        self._request_counts["code_generation"] += 1
    
    def record_trust_score(self, subject_id: str, score: float):
        """Record a trust score observation."""
        TRUST_SCORE.labels(
            node_id=self.node_id,
            subject_id=subject_id
        ).set(score)
    
    def record_chain_length(self, length: int):
        """Record hash chain length."""
        CHAIN_LENGTH.labels(node_id=self.node_id).set(length)
    
    def get_summary(self) -> Dict[str, Any]:
        """
        Get comprehensive metrics summary.
        Used for thesis experiment analysis.
        """
        uptime = time.time() - self._start_time
        
        return {
            "node_id": self.node_id,
            "uptime_seconds": uptime,
            "total_requests": sum(self._request_counts.values()),
            "request_breakdown": dict(self._request_counts),
            
            "policy_evaluation": {
                "count": self._policy_latencies.count,
                "mean_ms": round(self._policy_latencies.mean, 2),
                "min_ms": round(self._policy_latencies.min, 2),
                "max_ms": round(self._policy_latencies.max, 2),
                "p50_ms": round(self._policy_latencies.p50, 2),
                "p95_ms": round(self._policy_latencies.p95, 2),
                "p99_ms": round(self._policy_latencies.p99, 2)
            },
            
            "code_generation": {
                "count": self._codegen_latencies.count,
                "mean_ms": round(self._codegen_latencies.mean, 2),
                "min_ms": round(self._codegen_latencies.min, 2),
                "max_ms": round(self._codegen_latencies.max, 2),
                "p50_ms": round(self._codegen_latencies.p50, 2),
                "p95_ms": round(self._codegen_latencies.p95, 2),
                "p99_ms": round(self._codegen_latencies.p99, 2)
            },
            
            "by_model": {
                model: {
                    "count": record.count,
                    "mean_ms": round(record.mean, 2),
                    "p95_ms": round(record.p95, 2)
                }
                for model, record in self._model_latencies.items()
            },
            
            "overall": {
                "total_latency_mean_ms": round(self._total_latencies.mean, 2),
                "total_latency_p95_ms": round(self._total_latencies.p95, 2),
                "requests_per_second": round(sum(self._request_counts.values()) / uptime, 2) if uptime > 0 else 0
            }
        }
    
    def get_latency_histogram(self) -> Dict[str, Any]:
        """
        Get latency distribution for statistical analysis.
        Returns raw values for histogram plotting.
        """
        return {
            "policy_latencies": self._policy_latencies.values,
            "codegen_latencies": self._codegen_latencies.values,
            "total_latencies": self._total_latencies.values,
            "by_model": {
                model: record.values
                for model, record in self._model_latencies.items()
            }
        }
    
    def reset(self):
        """Reset all metrics (for new experiment run)."""
        self._policy_latencies = LatencyRecord()
        self._codegen_latencies = LatencyRecord()
        self._total_latencies = LatencyRecord()
        self._request_counts.clear()
        self._model_latencies.clear()
        self._start_time = time.time()
        logger.info("Metrics reset", node_id=self.node_id)
