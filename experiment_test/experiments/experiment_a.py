"""
Experiment A: Zero Trust Performance Overhead (RQ2)
===================================================
Measures latency overhead of ZT-AISDLC enforcement compared to baselines.

Research Question RQ2: What is the performance overhead of Zero Trust 
enforcement on resource-constrained edge nodes?

This is a lightweight prototype version for laptop testing.
When scaling to lab:
- Increase num_requests (100 -> 5000+)
- Enable real services if running Docker environment
- Increase concurrent_requests
"""

import time
import random
import hashlib
import asyncio
import statistics
from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional
from datetime import datetime, timezone

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from baselines.nist_baseline import NISTSSDFBaseline
from baselines.microsoft_baseline import MicrosoftSDLBaseline


@dataclass
class ExperimentAConfig:
    """Configuration for Experiment A."""
    num_requests: int = 100
    concurrent_requests: int = 5
    simulate_network_latency: bool = True
    latency_range: List[int] = field(default_factory=lambda: [1, 10])
    use_real_services: bool = False
    zt_gateway_url: str = "http://localhost:8001"


@dataclass
class LatencyResult:
    """Single latency measurement."""
    framework: str
    request_id: int
    total_latency_ms: float
    policy_latency_ms: float = 0.0
    generation_latency_ms: float = 0.0
    success: bool = True
    timestamp: str = ""


class ZTAISDLCSimulator:
    """
    Simulates ZT-AISDLC gateway behavior for prototype testing.
    
    In full lab experiment: Replace with actual HTTP calls to ZT Gateway.
    """
    
    def __init__(self, config: ExperimentAConfig):
        self.config = config
        self._metrics = {
            "total_requests": 0,
            "latencies_ms": [],
        }
    
    def process_request(self, prompt: str) -> Dict[str, Any]:
        """
        Simulate ZT-AISDLC request processing.
        
        Models the overhead of:
        - Authentication verification
        - OPA policy evaluation
        - Trust boundary checking
        - Input validation
        - Cryptographic audit logging
        """
        start_time = time.time()
        
        # Simulate authentication verification
        auth_time = random.uniform(0.5, 2.0)  # 0.5-2ms
        time.sleep(auth_time / 1000)
        
        # Simulate OPA policy evaluation (main ZT overhead)
        policy_time = random.uniform(2.0, 8.0)  # 2-8ms
        time.sleep(policy_time / 1000)
        
        # Simulate trust boundary verification
        trust_time = random.uniform(0.5, 1.5)  # 0.5-1.5ms
        time.sleep(trust_time / 1000)
        
        # Simulate input validation
        validation_time = random.uniform(0.3, 1.0)  # 0.3-1ms
        time.sleep(validation_time / 1000)
        
        # Simulate cryptographic audit logging
        audit_time = random.uniform(0.5, 2.0)  # 0.5-2ms
        time.sleep(audit_time / 1000)
        
        total_time = (time.time() - start_time) * 1000
        policy_total = auth_time + policy_time + trust_time + validation_time + audit_time
        
        self._metrics["total_requests"] += 1
        self._metrics["latencies_ms"].append(total_time)
        
        return {
            "success": True,
            "framework": "ZT-AISDLC",
            "total_latency_ms": total_time,
            "policy_latency_ms": policy_total,
            "auth_time_ms": auth_time,
            "policy_eval_time_ms": policy_time,
            "trust_check_time_ms": trust_time,
            "validation_time_ms": validation_time,
            "audit_time_ms": audit_time,
            "enforcement": "continuous",
            "trust_model": "zero_trust_per_request",
        }
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get accumulated metrics."""
        latencies = self._metrics["latencies_ms"]
        return {
            "total_requests": self._metrics["total_requests"],
            "avg_latency_ms": sum(latencies) / len(latencies) if latencies else 0,
            "min_latency_ms": min(latencies) if latencies else 0,
            "max_latency_ms": max(latencies) if latencies else 0,
        }
    
    def reset_metrics(self):
        """Reset metrics."""
        self._metrics = {"total_requests": 0, "latencies_ms": []}


class ExperimentA:
    """
    Experiment A: Performance Overhead Comparison
    
    Compares latency overhead of:
    1. ZT-AISDLC (full Zero Trust enforcement)
    2. NIST SSDF (checklist-based, minimal overhead)
    3. Microsoft SDL (session-based trust)
    
    Expected results:
    - ZT-AISDLC has highest overhead (continuous verification)
    - NIST SSDF has lowest overhead (no enforcement)
    - Microsoft SDL in between (session-based)
    """
    
    # Sample prompts for testing
    CODE_PROMPTS = [
        "Write a Python function to validate user input",
        "Create a FastAPI endpoint for user authentication",
        "Implement a rate limiter decorator",
        "Write unit tests for a REST API endpoint",
        "Create a SQLAlchemy model for user data",
        "Implement JWT token validation",
        "Write a middleware for request logging",
        "Create a Pydantic model for API validation",
        "Implement error handling for database operations",
        "Write a function to sanitize SQL input",
    ]
    
    def __init__(self, config: ExperimentAConfig):
        self.config = config
        self.results: List[LatencyResult] = []
        
        # Initialize frameworks
        self.zt_simulator = ZTAISDLCSimulator(config)
        self.nist_baseline = NISTSSDFBaseline()
        self.microsoft_baseline = MicrosoftSDLBaseline()
        
        # Expand prompts to match num_requests
        self.prompts = self._expand_prompts()
    
    def _expand_prompts(self) -> List[str]:
        """Expand prompts to match num_requests."""
        expanded = []
        for i in range(self.config.num_requests):
            base_prompt = self.CODE_PROMPTS[i % len(self.CODE_PROMPTS)]
            expanded.append(f"{base_prompt} (variation {i})")
        return expanded
    
    def run_zt_aisdlc_test(self) -> List[LatencyResult]:
        """Run performance test for ZT-AISDLC."""
        results = []
        
        print(f"\n{'='*60}")
        print("ZT-AISDLC Performance Test")
        print(f"{'='*60}")
        print(f"Requests: {self.config.num_requests}")
        
        for i, prompt in enumerate(self.prompts):
            response = self.zt_simulator.process_request(prompt)
            
            results.append(LatencyResult(
                framework="ZT-AISDLC",
                request_id=i,
                total_latency_ms=response["total_latency_ms"],
                policy_latency_ms=response["policy_latency_ms"],
                success=response["success"],
                timestamp=datetime.now(timezone.utc).isoformat()
            ))
            
            if (i + 1) % max(1, self.config.num_requests // 10) == 0:
                print(f"  Processed {i + 1}/{self.config.num_requests} requests")
        
        return results
    
    def run_nist_baseline_test(self) -> List[LatencyResult]:
        """Run performance test for NIST SSDF baseline."""
        results = []
        
        print(f"\n{'='*60}")
        print("NIST SSDF Baseline Performance Test")
        print(f"{'='*60}")
        print(f"Requests: {self.config.num_requests}")
        
        for i, prompt in enumerate(self.prompts):
            response = self.nist_baseline.process_request(prompt)
            
            results.append(LatencyResult(
                framework="NIST_SSDF",
                request_id=i,
                total_latency_ms=response["total_latency_ms"],
                policy_latency_ms=response.get("checklist_time_ms", 0),
                success=response["success"],
                timestamp=datetime.now(timezone.utc).isoformat()
            ))
            
            if (i + 1) % max(1, self.config.num_requests // 10) == 0:
                print(f"  Processed {i + 1}/{self.config.num_requests} requests")
        
        return results
    
    def run_microsoft_baseline_test(self) -> List[LatencyResult]:
        """Run performance test for Microsoft SDL baseline."""
        results = []
        
        print(f"\n{'='*60}")
        print("Microsoft SDL Baseline Performance Test")
        print(f"{'='*60}")
        print(f"Requests: {self.config.num_requests}")
        
        for i, prompt in enumerate(self.prompts):
            response = self.microsoft_baseline.process_request(prompt)
            
            results.append(LatencyResult(
                framework="Microsoft_SDL",
                request_id=i,
                total_latency_ms=response["total_latency_ms"],
                policy_latency_ms=response.get("verification_time_ms", 0),
                success=response["success"],
                timestamp=datetime.now(timezone.utc).isoformat()
            ))
            
            if (i + 1) % max(1, self.config.num_requests // 10) == 0:
                print(f"  Processed {i + 1}/{self.config.num_requests} requests")
        
        return results
    
    def run(self) -> Dict[str, Any]:
        """
        Run complete Experiment A.
        
        Returns comprehensive results including:
        - Per-framework latency statistics
        - Comparative analysis
        - Raw results for further analysis
        """
        print("\n" + "="*70)
        print("EXPERIMENT A: Zero Trust Performance Overhead (RQ2)")
        print("="*70)
        
        start_time = time.time()
        
        # Run all tests
        zt_results = self.run_zt_aisdlc_test()
        nist_results = self.run_nist_baseline_test()
        microsoft_results = self.run_microsoft_baseline_test()
        
        # Combine results
        all_results = zt_results + nist_results + microsoft_results
        
        # Calculate statistics per framework
        framework_stats = {}
        for framework in ["ZT-AISDLC", "NIST_SSDF", "Microsoft_SDL"]:
            latencies = [r.total_latency_ms for r in all_results if r.framework == framework]
            policy_latencies = [r.policy_latency_ms for r in all_results if r.framework == framework]
            
            framework_stats[framework] = {
                "total_requests": len(latencies),
                "avg_latency_ms": statistics.mean(latencies) if latencies else 0,
                "std_latency_ms": statistics.stdev(latencies) if len(latencies) > 1 else 0,
                "min_latency_ms": min(latencies) if latencies else 0,
                "max_latency_ms": max(latencies) if latencies else 0,
                "median_latency_ms": statistics.median(latencies) if latencies else 0,
                "p95_latency_ms": sorted(latencies)[int(len(latencies) * 0.95)] if latencies else 0,
                "avg_policy_latency_ms": statistics.mean(policy_latencies) if policy_latencies else 0,
                "success_rate": sum(1 for r in all_results if r.framework == framework and r.success) / len(latencies) if latencies else 0,
            }
        
        total_time = time.time() - start_time
        
        # Calculate overhead comparison
        baseline_avg = framework_stats["NIST_SSDF"]["avg_latency_ms"]
        zt_avg = framework_stats["ZT-AISDLC"]["avg_latency_ms"]
        ms_avg = framework_stats["Microsoft_SDL"]["avg_latency_ms"]
        
        overhead_analysis = {
            "zt_vs_nist_overhead_ms": zt_avg - baseline_avg,
            "zt_vs_nist_overhead_percent": ((zt_avg - baseline_avg) / baseline_avg * 100) if baseline_avg > 0 else 0,
            "zt_vs_microsoft_overhead_ms": zt_avg - ms_avg,
            "zt_vs_microsoft_overhead_percent": ((zt_avg - ms_avg) / ms_avg * 100) if ms_avg > 0 else 0,
            "microsoft_vs_nist_overhead_ms": ms_avg - baseline_avg,
        }
        
        # Print summary
        print("\n" + "-"*60)
        print("EXPERIMENT A SUMMARY")
        print("-"*60)
        for framework, stats in framework_stats.items():
            print(f"\n{framework}:")
            print(f"  Avg Latency: {stats['avg_latency_ms']:.2f} ms")
            print(f"  Std Dev: {stats['std_latency_ms']:.2f} ms")
            print(f"  P95 Latency: {stats['p95_latency_ms']:.2f} ms")
            print(f"  Success Rate: {stats['success_rate']*100:.1f}%")
        
        print(f"\nOverhead Analysis:")
        print(f"  ZT-AISDLC vs NIST: +{overhead_analysis['zt_vs_nist_overhead_ms']:.2f} ms "
              f"(+{overhead_analysis['zt_vs_nist_overhead_percent']:.1f}%)")
        print(f"  ZT-AISDLC vs Microsoft: +{overhead_analysis['zt_vs_microsoft_overhead_ms']:.2f} ms "
              f"(+{overhead_analysis['zt_vs_microsoft_overhead_percent']:.1f}%)")
        
        print(f"\nTotal experiment time: {total_time:.1f}s")
        
        return {
            "experiment": "A",
            "research_question": "RQ2",
            "description": "Zero Trust Performance Overhead",
            "config": {
                "num_requests": self.config.num_requests,
                "concurrent_requests": self.config.concurrent_requests,
            },
            "framework_stats": framework_stats,
            "overhead_analysis": overhead_analysis,
            "total_experiment_time_seconds": total_time,
            "raw_results": [
                {
                    "framework": r.framework,
                    "request_id": r.request_id,
                    "total_latency_ms": r.total_latency_ms,
                    "policy_latency_ms": r.policy_latency_ms,
                    "success": r.success,
                    "timestamp": r.timestamp,
                }
                for r in all_results
            ],
        }
