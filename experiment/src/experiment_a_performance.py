"""
Experiment A: Zero Trust Performance Overhead (RQ2)
===================================================
Measures latency overhead of ZT-AISDLC enforcement compared to baselines.

Research Question RQ2: What is the performance overhead of Zero Trust 
enforcement on resource-constrained edge nodes?
"""

import os
import sys
import time
import json
import csv
import random
import asyncio
import httpx
from datetime import datetime, timezone
from typing import Dict, Any, List
from dataclasses import dataclass, field
import statistics

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from baselines.nist_ssdf_baseline import NISTSSDFBaseline
from baselines.microsoft_sdl_baseline import MicrosoftSDLBaseline


@dataclass
class ExperimentConfig:
    """Configuration for Experiment A."""
    num_requests: int = 1000
    concurrent_requests: int = 10
    zt_gateway_url: str = "http://localhost:8001"  # Edge Node 1
    ollama_url: str = "http://localhost:11434"
    results_dir: str = "results"
    use_real_ai: bool = True  # Set to False for faster testing without Ollama


@dataclass
class LatencyResult:
    """Single latency measurement."""
    framework: str
    request_id: int
    total_latency_ms: float
    policy_latency_ms: float = 0.0
    generation_latency_ms: float = 0.0
    timestamp: str = ""
    success: bool = True
    error: str = ""


class ExperimentA:
    """
    Experiment A: Performance Overhead Comparison
    
    Compares:
    1. ZT-AISDLC (full Zero Trust enforcement)
    2. NIST SSDF (checklist-based, no enforcement)
    3. Microsoft SDL (threat model, session-based trust)
    """
    
    def __init__(self, config: ExperimentConfig):
        self.config = config
        self.results: List[LatencyResult] = []
        self.code_prompts = self._load_code_prompts()
        
    def _load_code_prompts(self) -> List[str]:
        """Load code generation prompts from FastAPI repo files."""
        prompts = [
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
        
        # Expand prompts to cover more variations
        expanded = []
        for i in range(self.config.num_requests // len(prompts) + 1):
            for prompt in prompts:
                expanded.append(f"{prompt} (variation {i})")
        
        return expanded[:self.config.num_requests]
    
    async def run_zt_aisdlc_test(self) -> List[LatencyResult]:
        """
        Run performance test against ZT-AISDLC gateway.
        
        This tests the FULL Zero Trust pipeline:
        - Authentication
        - Policy evaluation (OPA)
        - Trust boundary verification
        - AI code generation
        - Cryptographic audit logging
        """
        results = []
        
        print(f"\n{'='*60}")
        print("ZT-AISDLC Performance Test")
        print(f"{'='*60}")
        print(f"Target: {self.config.zt_gateway_url}")
        print(f"Requests: {self.config.num_requests}")
        
        async with httpx.AsyncClient(timeout=120.0) as client:
            for i, prompt in enumerate(self.code_prompts):
                start_time = time.time()
                
                try:
                    if self.config.use_real_ai:
                        # Full ZT-AISDLC request with AI generation
                        response = await client.post(
                            f"{self.config.zt_gateway_url}/api/v1/generate/code",
                            json={
                                "prompt": prompt,
                                "max_tokens": 256,
                                "temperature": 0.7
                            },
                            headers={
                                "X-Subject-ID": f"experiment-subject-{i % 10}",
                                "Authorization": "Bearer test-token"
                            }
                        )
                        
                        total_latency = (time.time() - start_time) * 1000
                        
                        if response.status_code == 200:
                            data = response.json()
                            results.append(LatencyResult(
                                framework="ZT-AISDLC",
                                request_id=i,
                                total_latency_ms=total_latency,
                                policy_latency_ms=data.get("total_latency_ms", 0) - data.get("generation_time_ms", 0),
                                generation_latency_ms=data.get("generation_time_ms", 0),
                                timestamp=datetime.now(timezone.utc).isoformat(),
                                success=True
                            ))
                        else:
                            results.append(LatencyResult(
                                framework="ZT-AISDLC",
                                request_id=i,
                                total_latency_ms=total_latency,
                                timestamp=datetime.now(timezone.utc).isoformat(),
                                success=False,
                                error=f"HTTP {response.status_code}"
                            ))
                    else:
                        # Simulated ZT-AISDLC for testing without services
                        # Simulates realistic overhead
                        policy_time = random.uniform(2, 10)  # 2-10ms policy eval
                        gen_time = random.uniform(500, 2000)  # 500-2000ms generation
                        total_time = policy_time + gen_time + random.uniform(1, 5)
                        
                        await asyncio.sleep(total_time / 1000)  # Simulate latency
                        
                        results.append(LatencyResult(
                            framework="ZT-AISDLC",
                            request_id=i,
                            total_latency_ms=total_time,
                            policy_latency_ms=policy_time,
                            generation_latency_ms=gen_time,
                            timestamp=datetime.now(timezone.utc).isoformat(),
                            success=True
                        ))
                        
                except Exception as e:
                    total_latency = (time.time() - start_time) * 1000
                    results.append(LatencyResult(
                        framework="ZT-AISDLC",
                        request_id=i,
                        total_latency_ms=total_latency,
                        timestamp=datetime.now(timezone.utc).isoformat(),
                        success=False,
                        error=str(e)
                    ))
                
                if (i + 1) % 100 == 0:
                    print(f"  Processed {i + 1}/{self.config.num_requests} requests")
        
        return results
    
    def run_nist_baseline_test(self) -> List[LatencyResult]:
        """
        Run performance test against NIST SSDF baseline.
        
        Key difference: No API enforcement, just checklist logging.
        """
        results = []
        baseline = NISTSSDFBaseline()
        
        print(f"\n{'='*60}")
        print("NIST SSDF Baseline Performance Test")
        print(f"{'='*60}")
        print(f"Method: Checklist-based (no enforcement)")
        print(f"Requests: {self.config.num_requests}")
        
        for i, prompt in enumerate(self.code_prompts):
            result = baseline.process_development_task(
                task_type="code_generation",
                content=prompt,
                subject_id=f"subject-{i % 10}"
            )
            
            results.append(LatencyResult(
                framework="NIST_SSDF",
                request_id=i,
                total_latency_ms=result["latency_ms"],
                policy_latency_ms=0,  # No policy evaluation
                generation_latency_ms=0,  # No AI generation in baseline
                timestamp=result["timestamp"],
                success=result["security_check"] == "passed"
            ))
            
            if (i + 1) % 100 == 0:
                print(f"  Processed {i + 1}/{self.config.num_requests} requests")
        
        return results
    
    def run_microsoft_sdl_test(self) -> List[LatencyResult]:
        """
        Run performance test against Microsoft SDL baseline.
        
        Key difference: Session-based trust, threat model checks only.
        """
        results = []
        baseline = MicrosoftSDLBaseline()
        
        print(f"\n{'='*60}")
        print("Microsoft SDL Baseline Performance Test")
        print(f"{'='*60}")
        print(f"Method: Threat model-based (session trust)")
        print(f"Requests: {self.config.num_requests}")
        
        # Establish session trust once (SDL approach)
        baseline.establish_trust("experiment-subject")
        
        for i, prompt in enumerate(self.code_prompts):
            result = baseline.process_development_task(
                task_type="code_generation",
                content=prompt,
                subject_id=f"subject-{i % 10}"
            )
            
            results.append(LatencyResult(
                framework="Microsoft_SDL",
                request_id=i,
                total_latency_ms=result["latency_ms"],
                policy_latency_ms=0,  # No per-request policy
                generation_latency_ms=0,  # No AI generation in baseline
                timestamp=result["timestamp"],
                success=not result["blocked"]
            ))
            
            if (i + 1) % 100 == 0:
                print(f"  Processed {i + 1}/{self.config.num_requests} requests")
        
        return results
    
    async def run_all_tests(self) -> Dict[str, Any]:
        """Run all performance tests and compile results."""
        all_results = []
        
        # Run ZT-AISDLC test
        zt_results = await self.run_zt_aisdlc_test()
        all_results.extend(zt_results)
        
        # Run NIST baseline test
        nist_results = self.run_nist_baseline_test()
        all_results.extend(nist_results)
        
        # Run Microsoft SDL baseline test
        sdl_results = self.run_microsoft_sdl_test()
        all_results.extend(sdl_results)
        
        self.results = all_results
        
        return self.analyze_results()
    
    def analyze_results(self) -> Dict[str, Any]:
        """Analyze and compile experiment results."""
        analysis = {
            "experiment": "A - Performance Overhead (RQ2)",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "config": {
                "num_requests": self.config.num_requests,
                "use_real_ai": self.config.use_real_ai
            },
            "frameworks": {}
        }
        
        # Group results by framework
        by_framework = {}
        for result in self.results:
            if result.framework not in by_framework:
                by_framework[result.framework] = []
            by_framework[result.framework].append(result)
        
        for framework, results in by_framework.items():
            latencies = [r.total_latency_ms for r in results if r.success]
            policy_latencies = [r.policy_latency_ms for r in results if r.success and r.policy_latency_ms > 0]
            
            if latencies:
                analysis["frameworks"][framework] = {
                    "total_requests": len(results),
                    "successful_requests": len(latencies),
                    "failed_requests": len(results) - len(latencies),
                    "latency": {
                        "mean_ms": round(statistics.mean(latencies), 2),
                        "median_ms": round(statistics.median(latencies), 2),
                        "min_ms": round(min(latencies), 2),
                        "max_ms": round(max(latencies), 2),
                        "std_dev_ms": round(statistics.stdev(latencies), 2) if len(latencies) > 1 else 0,
                        "p95_ms": round(sorted(latencies)[int(len(latencies) * 0.95)], 2) if latencies else 0,
                        "p99_ms": round(sorted(latencies)[int(len(latencies) * 0.99)], 2) if latencies else 0
                    },
                    "policy_overhead_ms": round(statistics.mean(policy_latencies), 2) if policy_latencies else 0
                }
        
        # Calculate overhead comparison
        if "ZT-AISDLC" in analysis["frameworks"] and "NIST_SSDF" in analysis["frameworks"]:
            zt_mean = analysis["frameworks"]["ZT-AISDLC"]["latency"]["mean_ms"]
            nist_mean = analysis["frameworks"]["NIST_SSDF"]["latency"]["mean_ms"]
            
            analysis["overhead_comparison"] = {
                "zt_vs_nist_overhead_ms": round(zt_mean - nist_mean, 2),
                "zt_vs_nist_overhead_percent": round((zt_mean - nist_mean) / nist_mean * 100, 2) if nist_mean > 0 else 0
            }
        
        if "ZT-AISDLC" in analysis["frameworks"] and "Microsoft_SDL" in analysis["frameworks"]:
            zt_mean = analysis["frameworks"]["ZT-AISDLC"]["latency"]["mean_ms"]
            sdl_mean = analysis["frameworks"]["Microsoft_SDL"]["latency"]["mean_ms"]
            
            if "overhead_comparison" not in analysis:
                analysis["overhead_comparison"] = {}
            
            analysis["overhead_comparison"]["zt_vs_sdl_overhead_ms"] = round(zt_mean - sdl_mean, 2)
            analysis["overhead_comparison"]["zt_vs_sdl_overhead_percent"] = round((zt_mean - sdl_mean) / sdl_mean * 100, 2) if sdl_mean > 0 else 0
        
        return analysis
    
    def export_results(self, output_dir: str):
        """Export results to CSV and JSON files."""
        os.makedirs(output_dir, exist_ok=True)
        
        # Export raw results to CSV
        csv_path = os.path.join(output_dir, "experiment_a_latency_results.csv")
        with open(csv_path, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                "framework", "request_id", "total_latency_ms", 
                "policy_latency_ms", "generation_latency_ms",
                "timestamp", "success", "error"
            ])
            for r in self.results:
                writer.writerow([
                    r.framework, r.request_id, r.total_latency_ms,
                    r.policy_latency_ms, r.generation_latency_ms,
                    r.timestamp, r.success, r.error
                ])
        
        # Export analysis to JSON
        analysis = self.analyze_results()
        json_path = os.path.join(output_dir, "experiment_a_analysis.json")
        with open(json_path, 'w') as f:
            json.dump(analysis, f, indent=2)
        
        print(f"\nResults exported to:")
        print(f"  - {csv_path}")
        print(f"  - {json_path}")
        
        return analysis


async def main():
    """Run Experiment A."""
    print("="*60)
    print("EXPERIMENT A: Zero Trust Performance Overhead (RQ2)")
    print("="*60)
    print(f"Start Time: {datetime.now()}")
    
    config = ExperimentConfig(
        num_requests=100,  # Reduced for initial testing
        use_real_ai=False  # Set to True when Ollama is running
    )
    
    experiment = ExperimentA(config)
    
    results = await experiment.run_all_tests()
    
    # Export results
    output_dir = os.path.join(os.path.dirname(__file__), "..", "results")
    analysis = experiment.export_results(output_dir)
    
    # Print summary
    print("\n" + "="*60)
    print("EXPERIMENT A SUMMARY")
    print("="*60)
    
    for framework, data in analysis.get("frameworks", {}).items():
        print(f"\n{framework}:")
        print(f"  Requests: {data['total_requests']} (Success: {data['successful_requests']})")
        print(f"  Mean Latency: {data['latency']['mean_ms']} ms")
        print(f"  P95 Latency: {data['latency']['p95_ms']} ms")
        if data.get('policy_overhead_ms', 0) > 0:
            print(f"  Policy Overhead: {data['policy_overhead_ms']} ms")
    
    if "overhead_comparison" in analysis:
        print("\nOverhead Comparison:")
        for key, value in analysis["overhead_comparison"].items():
            print(f"  {key}: {value}")
    
    print(f"\nEnd Time: {datetime.now()}")


if __name__ == "__main__":
    asyncio.run(main())
