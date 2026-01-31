"""
Experiment A: Real Performance Overhead Measurement
===================================================
Measures ACTUAL latency through real Docker containers:
- ZT-AISDLC Gateway (with OPA, cryptographic audit, input validation)
- Direct Ollama (baseline without ZT controls)
- NIST SSDF simulation (checklist-based, minimal enforcement)
- Microsoft SDL simulation (session-based trust)

This is the thesis-grade implementation using real services.
"""

import os
import sys
import time
import json
import hashlib
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional
from datetime import datetime, timezone

# Add parent to path for consolidated structure
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from clients.zt_gateway_client import ZTGatewayClient, GatewayResponse
from clients.ollama_client import OllamaClient, LLMResponse
from clients.opa_client import OPAClient

# Framework integration - load subject and boundary definitions
from framework import (
    FrameworkLoader,
    get_framework_loader,
    get_subject_definition,
    get_trust_boundary,
    validate_subject_access,
)


@dataclass
class PerformanceResult:
    """Single performance measurement result."""
    framework: str
    request_id: int
    prompt: str
    
    # Timing breakdown (all in milliseconds)
    total_latency_ms: float
    policy_latency_ms: float = 0.0
    auth_latency_ms: float = 0.0
    validation_latency_ms: float = 0.0
    inference_latency_ms: float = 0.0
    audit_latency_ms: float = 0.0
    
    success: bool = True
    error: Optional[str] = None
    timestamp: str = ""
    node_id: str = ""


@dataclass
class ExperimentAConfig:
    """Configuration for Experiment A."""
    num_requests: int = 100
    warmup_requests: int = 10
    
    # Gateway endpoints
    zt_gateway_url: str = "http://localhost:8001"  # Edge gateway 1
    ollama_url: str = "http://localhost:11434"
    opa_url: str = "http://localhost:8181"
    
    # LLM settings
    model: str = "phi3:mini"
    max_tokens: int = 256
    
    # Subject identity (framework-based)
    subject_type: str = "developer"  # Maps to subjects/developer-subject.yaml
    trust_boundary: str = "implementation"  # Maps to trust-boundaries/implementation-boundary.yaml


# Test prompts for code generation (realistic SDLC tasks)
CODE_PROMPTS = [
    "Write a Python function to validate email addresses using regex",
    "Create a FastAPI endpoint for user authentication with JWT",
    "Implement a rate limiter decorator in Python",
    "Write unit tests for a REST API user endpoint",
    "Create a SQLAlchemy model for user profiles with relationships",
    "Implement JWT token validation middleware",
    "Write a logging middleware for FastAPI",
    "Create a Pydantic model for API request validation",
    "Implement error handling for database operations",
    "Write a function to sanitize SQL input against injection",
    "Create a Redis caching decorator for API responses",
    "Implement password hashing using bcrypt",
    "Write a health check endpoint for microservices",
    "Create a retry mechanism with exponential backoff",
    "Implement CORS middleware configuration",
    "Write a file upload handler with validation",
    "Create a database migration script",
    "Implement API versioning strategy",
    "Write a WebSocket connection handler",
    "Create a background task queue processor",
]


class RealExperimentA:
    """
    Experiment A: Real Performance Overhead Comparison
    
    Compares ACTUAL latency of:
    1. ZT-AISDLC Gateway (full Zero Trust enforcement via Docker)
    2. Direct Ollama (no security controls - raw baseline)
    3. NIST SSDF pattern (minimal policy check)
    4. Microsoft SDL pattern (session-based with periodic verification)
    
    Framework Integration:
    - Subject definitions loaded from subjects/*.yaml
    - Trust boundaries loaded from trust-boundaries/*.yaml
    - Capabilities validated against boundary requirements
    """
    
    def __init__(self, config: ExperimentAConfig):
        self.config = config
        self.results: List[PerformanceResult] = []
        
        # Load framework definitions
        self._load_framework()
        
        # Initialize real service clients
        self.zt_client = ZTGatewayClient(config.zt_gateway_url)
        self.ollama_client = OllamaClient(config.ollama_url, config.model)
        self.opa_client = OPAClient(config.opa_url)
        
        # Expand prompts
        self.prompts = self._expand_prompts()
        
        # Session state for SDL baseline
        self._sdl_session_verified = False
        self._sdl_session_requests = 0
        self._sdl_verification_interval = 10
    
    def _load_framework(self):
        """Load and validate framework definitions from YAML specs."""
        from pathlib import Path
        
        # Get framework root (two levels up from this file)
        framework_root = Path(__file__).parent.parent.parent
        
        # Create framework loader for full summary
        self.framework_loader = FrameworkLoader(framework_root)
        self.framework_loader.load_all()
        
        # Get framework summary for documentation
        self.framework_summary = self.framework_loader.get_framework_summary()
        
        # Load subject definition
        self.subject = self.framework_loader.get_subject(self.config.subject_type)
        if not self.subject:
            raise ValueError(f"Subject type '{self.config.subject_type}' not found in framework")
        
        # Load trust boundary definition
        self.boundary = self.framework_loader.get_boundary(self.config.trust_boundary)
        if not self.boundary:
            raise ValueError(f"Trust boundary '{self.config.trust_boundary}' not found in framework")
        
        # Get applicable threats for this boundary
        self.applicable_threats = self.framework_loader.get_applicable_threats(self.config.trust_boundary)
        
        # Validate subject has access to boundary
        access_result = validate_subject_access(
            self.subject, 
            self.boundary,
            required_capabilities=["CAP-ART-020", "CAP-ART-021"]  # Code generation capabilities
        )
        
        if not access_result['allowed']:
            raise PermissionError(
                f"Subject '{self.config.subject_type}' denied access to "
                f"'{self.config.trust_boundary}' boundary: {access_result['reason']}"
            )
        
        print(f"\n{'='*60}")
        print("ZT-AISDLC Framework Loaded")
        print(f"{'='*60}")
        print(f"✓ Subjects loaded: {self.framework_summary['subjects']['count']}")
        print(f"✓ Trust boundaries: {self.framework_summary['trust_boundaries']['count']}")
        print(f"✓ Threats catalogued: {self.framework_summary['threat_model']['total_threats']}")
        print(f"✓ Mitigations defined: {self.framework_summary['threat_model']['total_mitigations']}")
        print(f"✓ Artifact types: {self.framework_summary['artifact_schema']['artifact_types']}")
        print(f"\nExperiment Context:")
        print(f"  Subject: {self.subject.subject_id} (type: {self.subject.subject_type})")
        print(f"  Boundary: {self.boundary.boundary_id} (phase: {self.boundary.phase})")
        print(f"  Subject trust level: {self.subject.initial_trust_score}")
        print(f"  Required trust: {self.boundary.get_minimum_trust_score(self.config.subject_type)}")
        print(f"  Subject capabilities: {len(self.subject.capabilities)}")
        print(f"  Applicable threats: {len(self.applicable_threats)}")
    
    @property
    def subject_id(self) -> str:
        """Get the subject ID from framework definition."""
        return self.subject.subject_id if self.subject else self.config.subject_type
    
    def _expand_prompts(self) -> List[str]:
        """Expand prompts to match num_requests."""
        expanded = []
        for i in range(self.config.num_requests):
            base_prompt = CODE_PROMPTS[i % len(CODE_PROMPTS)]
            expanded.append(f"{base_prompt} (request {i+1})")
        return expanded
    
    def _warmup(self):
        """Warmup the services to avoid cold start bias."""
        print(f"\nWarming up with {self.config.warmup_requests} requests...")
        
        for i in range(self.config.warmup_requests):
            prompt = f"Write a simple Python function #{i}"
            # Warmup ZT Gateway
            self.zt_client.generate_code(prompt, self.subject_id)
            # Warmup Ollama directly
            self.ollama_client.generate(prompt)
        
        print("Warmup complete.")
    
    def run_zt_aisdlc_test(self) -> List[PerformanceResult]:
        """
        Run performance test through REAL ZT-AISDLC Gateway.
        
        Each request goes through:
        - Authentication verification
        - OPA policy evaluation
        - Trust boundary check
        - Input validation (threat detection)
        - LLM inference via Ollama
        - Output validation
        - Cryptographic audit logging
        """
        results = []
        
        print(f"\n{'='*60}")
        print("ZT-AISDLC REAL Performance Test")
        print(f"{'='*60}")
        print(f"Gateway: {self.config.zt_gateway_url}")
        print(f"Requests: {self.config.num_requests}")
        
        self.zt_client.reset_metrics()
        
        for i, prompt in enumerate(self.prompts):
            response = self.zt_client.generate_code(
                prompt=prompt,
                subject_id=self.subject_id,
                model=self.config.model,
                max_tokens=self.config.max_tokens
            )
            
            results.append(PerformanceResult(
                framework="ZT-AISDLC",
                request_id=i,
                prompt=prompt[:50],
                total_latency_ms=response.total_latency_ms,
                policy_latency_ms=response.policy_latency_ms,
                auth_latency_ms=response.auth_latency_ms,
                validation_latency_ms=response.validation_latency_ms,
                inference_latency_ms=response.inference_latency_ms,
                audit_latency_ms=response.audit_latency_ms,
                success=response.success,
                error=response.error,
                timestamp=datetime.now(timezone.utc).isoformat(),
                node_id=response.node_id
            ))
            
            if (i + 1) % 10 == 0:
                print(f"  Processed {i+1}/{self.config.num_requests} requests")
        
        return results
    
    def run_direct_ollama_test(self) -> List[PerformanceResult]:
        """
        Run performance test directly through Ollama (NO ZT controls).
        
        This is the raw baseline - just LLM inference without any
        security enforcement.
        """
        results = []
        
        print(f"\n{'='*60}")
        print("Direct Ollama Baseline (No ZT Controls)")
        print(f"{'='*60}")
        print(f"Ollama: {self.config.ollama_url}")
        print(f"Requests: {self.config.num_requests}")
        
        self.ollama_client.reset_metrics()
        
        for i, prompt in enumerate(self.prompts):
            response = self.ollama_client.generate(
                prompt=prompt,
                model=self.config.model,
                max_tokens=self.config.max_tokens
            )
            
            results.append(PerformanceResult(
                framework="Direct_Ollama",
                request_id=i,
                prompt=prompt[:50],
                total_latency_ms=response.total_latency_ms,
                inference_latency_ms=response.inference_latency_ms,
                success=response.success,
                error=response.error,
                timestamp=datetime.now(timezone.utc).isoformat(),
                node_id="direct"
            ))
            
            if (i + 1) % 10 == 0:
                print(f"  Processed {i+1}/{self.config.num_requests} requests")
        
        return results
    
    def run_nist_ssdf_test(self) -> List[PerformanceResult]:
        """
        Run NIST SSDF-style baseline.
        
        NIST SSDF is checklist-based with minimal runtime enforcement.
        We simulate this by:
        - Single policy check at start (not per-request)
        - Direct Ollama call (no per-request validation)
        - Basic logging (not cryptographic)
        """
        results = []
        
        print(f"\n{'='*60}")
        print("NIST SSDF Baseline (Checklist-Based)")
        print(f"{'='*60}")
        print(f"Requests: {self.config.num_requests}")
        
        # NIST SSDF: One-time policy check at session start
        start_policy = time.time()
        policy_result = self.opa_client.evaluate_trust_boundary(
            subject_id=self.subject_id,
            subject_type="ai_agent",
            resource="/api/v1/generate",
            action="POST"
        )
        initial_policy_time = (time.time() - start_policy) * 1000
        print(f"  Initial policy check: {initial_policy_time:.2f}ms")
        
        for i, prompt in enumerate(self.prompts):
            start_time = time.time()
            
            # Minimal logging (just timestamp, not cryptographic)
            log_start = time.time()
            _ = hashlib.md5(prompt.encode()).hexdigest()  # Simple hash, not SHA256 chain
            log_time = (time.time() - log_start) * 1000
            
            # Direct Ollama call
            response = self.ollama_client.generate(
                prompt=prompt,
                model=self.config.model,
                max_tokens=self.config.max_tokens
            )
            
            total_time = (time.time() - start_time) * 1000
            
            results.append(PerformanceResult(
                framework="NIST_SSDF",
                request_id=i,
                prompt=prompt[:50],
                total_latency_ms=total_time,
                policy_latency_ms=initial_policy_time / self.config.num_requests,  # Amortized
                inference_latency_ms=response.inference_latency_ms,
                audit_latency_ms=log_time,
                success=response.success,
                error=response.error,
                timestamp=datetime.now(timezone.utc).isoformat(),
                node_id="nist-baseline"
            ))
            
            if (i + 1) % 10 == 0:
                print(f"  Processed {i+1}/{self.config.num_requests} requests")
        
        return results
    
    def run_microsoft_sdl_test(self) -> List[PerformanceResult]:
        """
        Run Microsoft SDL-style baseline.
        
        Microsoft SDL uses session-based trust with periodic verification.
        We simulate this by:
        - Policy check every N requests (not every request)
        - Session-based authentication
        - Standard logging
        """
        results = []
        
        print(f"\n{'='*60}")
        print("Microsoft SDL Baseline (Session-Based Trust)")
        print(f"{'='*60}")
        print(f"Requests: {self.config.num_requests}")
        print(f"Re-verification every {self._sdl_verification_interval} requests")
        
        self._sdl_session_verified = False
        self._sdl_session_requests = 0
        
        for i, prompt in enumerate(self.prompts):
            start_time = time.time()
            policy_time = 0.0
            
            # Session-based: verify every N requests
            if not self._sdl_session_verified or self._sdl_session_requests >= self._sdl_verification_interval:
                policy_start = time.time()
                _ = self.opa_client.evaluate_trust_boundary(
                    subject_id=self.subject_id,
                    subject_type="ai_agent",
                    resource="/api/v1/generate",
                    action="POST"
                )
                policy_time = (time.time() - policy_start) * 1000
                self._sdl_session_verified = True
                self._sdl_session_requests = 0
            
            self._sdl_session_requests += 1
            
            # Standard logging
            log_start = time.time()
            _ = json.dumps({"prompt": prompt[:100], "timestamp": time.time()})
            log_time = (time.time() - log_start) * 1000
            
            # Ollama call
            response = self.ollama_client.generate(
                prompt=prompt,
                model=self.config.model,
                max_tokens=self.config.max_tokens
            )
            
            total_time = (time.time() - start_time) * 1000
            
            results.append(PerformanceResult(
                framework="Microsoft_SDL",
                request_id=i,
                prompt=prompt[:50],
                total_latency_ms=total_time,
                policy_latency_ms=policy_time,
                inference_latency_ms=response.inference_latency_ms,
                audit_latency_ms=log_time,
                success=response.success,
                error=response.error,
                timestamp=datetime.now(timezone.utc).isoformat(),
                node_id="sdl-baseline"
            ))
            
            if (i + 1) % 10 == 0:
                print(f"  Processed {i+1}/{self.config.num_requests} requests")
        
        return results
    
    def run(self, warmup: bool = True) -> Dict[str, Any]:
        """Run complete Experiment A with all frameworks."""
        print("\n" + "=" * 70)
        print("EXPERIMENT A: Real Performance Overhead Comparison")
        print("=" * 70)
        
        start_time = time.time()
        
        # Warmup
        if warmup:
            self._warmup()
        
        # Run all tests
        zt_results = self.run_zt_aisdlc_test()
        direct_results = self.run_direct_ollama_test()
        nist_results = self.run_nist_ssdf_test()
        sdl_results = self.run_microsoft_sdl_test()
        
        # Combine results
        self.results = zt_results + direct_results + nist_results + sdl_results
        
        # Calculate statistics
        total_time = time.time() - start_time
        
        def calc_stats(results: List[PerformanceResult]) -> Dict[str, float]:
            if not results:
                return {}
            latencies = [r.total_latency_ms for r in results if r.success]
            if not latencies:
                return {"error": "No successful requests"}
            
            import statistics
            sorted_lat = sorted(latencies)
            
            return {
                "count": len(latencies),
                "success_rate": len(latencies) / len(results) * 100,
                "mean_ms": statistics.mean(latencies),
                "std_ms": statistics.stdev(latencies) if len(latencies) > 1 else 0,
                "min_ms": min(latencies),
                "max_ms": max(latencies),
                "median_ms": statistics.median(latencies),
                "p95_ms": sorted_lat[int(len(sorted_lat) * 0.95)] if len(sorted_lat) > 1 else sorted_lat[0],
                "p99_ms": sorted_lat[int(len(sorted_lat) * 0.99)] if len(sorted_lat) > 1 else sorted_lat[0],
            }
        
        framework_stats = {
            "ZT-AISDLC": calc_stats(zt_results),
            "Direct_Ollama": calc_stats(direct_results),
            "NIST_SSDF": calc_stats(nist_results),
            "Microsoft_SDL": calc_stats(sdl_results),
        }
        
        # Calculate overhead
        baseline_mean = framework_stats["Direct_Ollama"].get("mean_ms", 1)
        zt_mean = framework_stats["ZT-AISDLC"].get("mean_ms", 0)
        nist_mean = framework_stats["NIST_SSDF"].get("mean_ms", 0)
        sdl_mean = framework_stats["Microsoft_SDL"].get("mean_ms", 0)
        
        overhead_analysis = {
            "zt_vs_direct_ms": zt_mean - baseline_mean,
            "zt_vs_direct_percent": ((zt_mean - baseline_mean) / baseline_mean * 100) if baseline_mean else 0,
            "nist_vs_direct_ms": nist_mean - baseline_mean,
            "nist_vs_direct_percent": ((nist_mean - baseline_mean) / baseline_mean * 100) if baseline_mean else 0,
            "sdl_vs_direct_ms": sdl_mean - baseline_mean,
            "sdl_vs_direct_percent": ((sdl_mean - baseline_mean) / baseline_mean * 100) if baseline_mean else 0,
            "zt_overhead_justified": "ZT provides continuous verification vs periodic/none",
        }
        
        # Print summary
        print("\n" + "-" * 60)
        print("EXPERIMENT A RESULTS (REAL MEASUREMENTS)")
        print("-" * 60)
        
        for framework, stats in framework_stats.items():
            print(f"\n{framework}:")
            print(f"  Mean Latency: {stats.get('mean_ms', 0):.2f} ± {stats.get('std_ms', 0):.2f} ms")
            print(f"  P95 Latency: {stats.get('p95_ms', 0):.2f} ms")
            print(f"  Success Rate: {stats.get('success_rate', 0):.1f}%")
        
        print(f"\nOverhead Analysis:")
        print(f"  ZT-AISDLC vs Direct: +{overhead_analysis['zt_vs_direct_ms']:.2f} ms ({overhead_analysis['zt_vs_direct_percent']:.1f}%)")
        print(f"  NIST vs Direct: +{overhead_analysis['nist_vs_direct_ms']:.2f} ms ({overhead_analysis['nist_vs_direct_percent']:.1f}%)")
        print(f"  SDL vs Direct: +{overhead_analysis['sdl_vs_direct_ms']:.2f} ms ({overhead_analysis['sdl_vs_direct_percent']:.1f}%)")
        
        print(f"\nTotal experiment time: {total_time:.1f}s")
        
        return {
            "experiment": "A",
            "description": "Real Performance Overhead Comparison",
            "config": {
                "num_requests": self.config.num_requests,
                "model": self.config.model,
                "gateway_url": self.config.zt_gateway_url,
            },
            "framework_stats": framework_stats,
            "overhead_analysis": overhead_analysis,
            "total_time_seconds": total_time,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
    
    def close(self):
        """Clean up resources."""
        self.zt_client.close()
        self.ollama_client.close()
        self.opa_client.close()


if __name__ == "__main__":
    # Run experiment
    config = ExperimentAConfig(
        num_requests=20,  # Small test
        warmup_requests=3,
    )
    
    experiment = RealExperimentA(config)
    
    try:
        results = experiment.run()
        
        # Save results
        with open("experiment_a_real_results.json", "w") as f:
            json.dump(results, f, indent=2)
        
        print(f"\nResults saved to experiment_a_real_results.json")
    finally:
        experiment.close()
