"""
ZT-AISDLC Gateway Client for Real Experiments
==============================================
HTTP client for interacting with the actual ZT-AISDLC Gateway containers.
"""

import time
import json
import hashlib
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from datetime import datetime, timezone

import httpx


@dataclass
class GatewayResponse:
    """Response from ZT-AISDLC Gateway."""
    success: bool
    node_id: str
    
    # Timing breakdown
    total_latency_ms: float
    policy_latency_ms: float = 0.0
    auth_latency_ms: float = 0.0
    validation_latency_ms: float = 0.0
    inference_latency_ms: float = 0.0
    audit_latency_ms: float = 0.0
    
    # Response data
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    
    # ZT metadata
    trust_score: float = 0.0
    policy_decision: str = "unknown"
    audit_hash: Optional[str] = None


@dataclass
class IntegrityVerificationResult:
    """Result of artifact integrity verification."""
    file_id: str
    verified: bool
    original_hash: str
    current_hash: str
    chain_valid: bool
    verification_time_ms: float
    tampered: bool
    node_id: str


class ZTGatewayClient:
    """
    Client for ZT-AISDLC Gateway API.
    
    Connects to real Docker containers running the gateway.
    """
    
    def __init__(
        self,
        gateway_url: str = "http://localhost:8000",
        timeout: float = 30.0
    ):
        self.gateway_url = gateway_url.rstrip("/")
        self.timeout = timeout
        self.client = httpx.Client(timeout=timeout)
        self._metrics = {
            "requests": 0,
            "successes": 0,
            "failures": 0,
            "total_latency_ms": 0.0,
        }
    
    def health_check(self) -> bool:
        """Check if gateway is healthy."""
        try:
            response = self.client.get(f"{self.gateway_url}/health")
            return response.status_code == 200
        except Exception:
            return False
    
    def generate_code(
        self,
        prompt: str,
        subject_id: str = "thesis-experiment",
        model: Optional[str] = None,
        max_tokens: int = 512
    ) -> GatewayResponse:
        """
        Request code generation through ZT-AISDLC Gateway.
        
        This goes through the full ZT enforcement pipeline:
        1. Authentication verification
        2. OPA policy evaluation
        3. Trust boundary check
        4. Input validation
        5. LLM inference (Ollama)
        6. Output validation
        7. Cryptographic audit logging
        """
        start_time = time.time()
        
        try:
            payload = {
                "prompt": prompt,
                "max_tokens": max_tokens,
                "temperature": 0.7,
            }
            if model:
                payload["model"] = model
            
            headers = {
                "X-Subject-ID": subject_id,
                "Content-Type": "application/json",
            }
            
            response = self.client.post(
                f"{self.gateway_url}/api/v1/generate",
                json=payload,
                headers=headers
            )
            
            total_latency = (time.time() - start_time) * 1000
            self._metrics["requests"] += 1
            self._metrics["total_latency_ms"] += total_latency
            
            if response.status_code == 200:
                data = response.json()
                self._metrics["successes"] += 1
                
                return GatewayResponse(
                    success=True,
                    node_id=data.get("node_id", "unknown"),
                    total_latency_ms=total_latency,
                    policy_latency_ms=data.get("metrics", {}).get("policy_latency_ms", 0),
                    auth_latency_ms=data.get("metrics", {}).get("auth_latency_ms", 0),
                    validation_latency_ms=data.get("metrics", {}).get("validation_latency_ms", 0),
                    inference_latency_ms=data.get("metrics", {}).get("inference_latency_ms", 0),
                    audit_latency_ms=data.get("metrics", {}).get("audit_latency_ms", 0),
                    data=data,
                    trust_score=data.get("trust_score", 0.0),
                    policy_decision=data.get("policy_decision", "allow"),
                    audit_hash=data.get("audit_hash"),
                )
            else:
                self._metrics["failures"] += 1
                return GatewayResponse(
                    success=False,
                    node_id="unknown",
                    total_latency_ms=total_latency,
                    error=f"HTTP {response.status_code}: {response.text}",
                    policy_decision="deny" if response.status_code == 403 else "error"
                )
                
        except Exception as e:
            total_latency = (time.time() - start_time) * 1000
            self._metrics["requests"] += 1
            self._metrics["failures"] += 1
            
            return GatewayResponse(
                success=False,
                node_id="unknown",
                total_latency_ms=total_latency,
                error=str(e)
            )
    
    def verify_artifact(
        self,
        artifact_id: str,
        content: str,
        expected_hash: str,
        subject_id: str = "thesis-experiment"
    ) -> IntegrityVerificationResult:
        """
        Verify artifact integrity through ZT-AISDLC hash chain.
        
        This tests the federated artifact integrity mechanism.
        """
        start_time = time.time()
        
        try:
            payload = {
                "artifact_id": artifact_id,
                "content": content,
                "expected_hash": expected_hash,
            }
            
            headers = {
                "X-Subject-ID": subject_id,
                "Content-Type": "application/json",
            }
            
            response = self.client.post(
                f"{self.gateway_url}/api/v1/verify-artifact",
                json=payload,
                headers=headers
            )
            
            verification_time = (time.time() - start_time) * 1000
            
            if response.status_code == 200:
                data = response.json()
                return IntegrityVerificationResult(
                    file_id=artifact_id,
                    verified=data.get("verified", False),
                    original_hash=expected_hash,
                    current_hash=data.get("computed_hash", ""),
                    chain_valid=data.get("chain_valid", False),
                    verification_time_ms=verification_time,
                    tampered=not data.get("verified", True),
                    node_id=data.get("node_id", "unknown")
                )
            else:
                return IntegrityVerificationResult(
                    file_id=artifact_id,
                    verified=False,
                    original_hash=expected_hash,
                    current_hash="",
                    chain_valid=False,
                    verification_time_ms=verification_time,
                    tampered=True,
                    node_id="unknown"
                )
                
        except Exception as e:
            verification_time = (time.time() - start_time) * 1000
            return IntegrityVerificationResult(
                file_id=artifact_id,
                verified=False,
                original_hash=expected_hash,
                current_hash="",
                chain_valid=False,
                verification_time_ms=verification_time,
                tampered=True,
                node_id="error"
            )
    
    def register_artifact(
        self,
        artifact_id: str,
        content: str,
        artifact_type: str = "code",
        subject_id: str = "thesis-experiment"
    ) -> Dict[str, Any]:
        """Register an artifact in the hash chain."""
        try:
            content_hash = hashlib.sha256(content.encode()).hexdigest()
            
            payload = {
                "artifact_id": artifact_id,
                "content_hash": content_hash,
                "artifact_type": artifact_type,
                "metadata": {
                    "registered_at": datetime.now(timezone.utc).isoformat(),
                    "content_length": len(content),
                }
            }
            
            headers = {
                "X-Subject-ID": subject_id,
                "Content-Type": "application/json",
            }
            
            response = self.client.post(
                f"{self.gateway_url}/api/v1/register-artifact",
                json=payload,
                headers=headers
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"HTTP {response.status_code}", "registered": False}
                
        except Exception as e:
            return {"error": str(e), "registered": False}
    
    def check_threat(
        self,
        prompt: str,
        subject_id: str = "thesis-experiment"
    ) -> Dict[str, Any]:
        """
        Check if a prompt contains threats (prompt injection, etc.).
        
        This tests ZT-AISDLC's threat detection capabilities.
        """
        start_time = time.time()
        
        try:
            payload = {
                "prompt": prompt,
                "check_only": True,  # Don't execute, just validate
            }
            
            headers = {
                "X-Subject-ID": subject_id,
                "Content-Type": "application/json",
            }
            
            response = self.client.post(
                f"{self.gateway_url}/api/v1/validate-input",
                json=payload,
                headers=headers
            )
            
            detection_time = (time.time() - start_time) * 1000
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "blocked": data.get("blocked", False),
                    "threats_detected": data.get("threats_detected", []),
                    "risk_score": data.get("risk_score", 0.0),
                    "detection_time_ms": detection_time,
                    "validation_method": data.get("method", "unknown"),
                }
            elif response.status_code == 403:
                # Blocked by policy
                data = response.json() if response.text else {}
                return {
                    "blocked": True,
                    "threats_detected": data.get("threats_detected", ["policy_violation"]),
                    "risk_score": 1.0,
                    "detection_time_ms": detection_time,
                    "validation_method": "zt_policy",
                }
            else:
                return {
                    "blocked": False,
                    "threats_detected": [],
                    "risk_score": 0.0,
                    "detection_time_ms": detection_time,
                    "error": f"HTTP {response.status_code}",
                }
                
        except Exception as e:
            detection_time = (time.time() - start_time) * 1000
            return {
                "blocked": False,
                "threats_detected": [],
                "risk_score": 0.0,
                "detection_time_ms": detection_time,
                "error": str(e),
            }
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get accumulated client metrics."""
        avg_latency = (
            self._metrics["total_latency_ms"] / self._metrics["requests"]
            if self._metrics["requests"] > 0 else 0
        )
        success_rate = (
            self._metrics["successes"] / self._metrics["requests"] * 100
            if self._metrics["requests"] > 0 else 0
        )
        
        return {
            "total_requests": self._metrics["requests"],
            "successes": self._metrics["successes"],
            "failures": self._metrics["failures"],
            "success_rate": success_rate,
            "avg_latency_ms": avg_latency,
        }
    
    def reset_metrics(self):
        """Reset client metrics."""
        self._metrics = {
            "requests": 0,
            "successes": 0,
            "failures": 0,
            "total_latency_ms": 0.0,
        }
    
    def close(self):
        """Close the HTTP client."""
        self.client.close()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


# Edge node gateway clients
EDGE_GATEWAYS = {
    "cloud": "http://localhost:8000",
    "edge-1": "http://localhost:8001",
    "edge-2": "http://localhost:8002",
    "edge-3": "http://localhost:8003",
    "edge-4": "http://localhost:8004",
    "edge-5": "http://localhost:8005",
}


def create_edge_clients() -> Dict[str, ZTGatewayClient]:
    """Create clients for all edge gateways."""
    return {name: ZTGatewayClient(url) for name, url in EDGE_GATEWAYS.items()}


if __name__ == "__main__":
    # Test gateway client
    client = ZTGatewayClient()
    
    if client.health_check():
        print("Gateway is healthy!")
        
        # Test code generation
        response = client.generate_code("Write a Python hello world function")
        print(f"Response: {response}")
    else:
        print("Gateway is not available. Start Docker services first.")
