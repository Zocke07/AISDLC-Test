"""
OPA Policy Client for Real Experiments
======================================
Direct client for Open Policy Agent evaluations.
"""

import time
import json
from dataclasses import dataclass
from typing import Dict, Any, Optional, List

import httpx


@dataclass
class PolicyDecision:
    """Result of OPA policy evaluation."""
    allowed: bool
    policy_path: str
    evaluation_time_ms: float
    reason: Optional[str] = None
    bindings: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class OPAClient:
    """
    Client for Open Policy Agent.
    
    Directly queries OPA for policy decisions, bypassing the gateway
    for baseline comparisons.
    """
    
    def __init__(
        self,
        opa_url: str = "http://localhost:8181",
        timeout: float = 10.0
    ):
        self.opa_url = opa_url.rstrip("/")
        self.timeout = timeout
        self.client = httpx.Client(timeout=timeout)
        self._metrics = {
            "evaluations": 0,
            "total_time_ms": 0.0,
            "allowed": 0,
            "denied": 0,
        }
    
    def health_check(self) -> bool:
        """Check if OPA is healthy."""
        try:
            response = self.client.get(f"{self.opa_url}/health")
            return response.status_code == 200
        except Exception:
            return False
    
    def evaluate(
        self,
        policy_path: str,
        input_data: Dict[str, Any]
    ) -> PolicyDecision:
        """
        Evaluate a policy with given input.
        
        Args:
            policy_path: OPA policy path (e.g., "zt_aisdlc/trust_boundary/allow")
            input_data: Input document for policy evaluation
            
        Returns:
            PolicyDecision with result and timing
        """
        start_time = time.time()
        
        try:
            # Convert policy path to URL
            url_path = policy_path.replace(".", "/")
            url = f"{self.opa_url}/v1/data/{url_path}"
            
            payload = {"input": input_data}
            
            response = self.client.post(url, json=payload)
            
            eval_time = (time.time() - start_time) * 1000
            self._metrics["evaluations"] += 1
            self._metrics["total_time_ms"] += eval_time
            
            if response.status_code == 200:
                data = response.json()
                result = data.get("result", False)
                
                # Handle different result formats
                if isinstance(result, dict):
                    allowed = result.get("allow", result.get("allowed", False))
                    reason = result.get("reason")
                    bindings = result.get("bindings")
                else:
                    allowed = bool(result)
                    reason = None
                    bindings = None
                
                if allowed:
                    self._metrics["allowed"] += 1
                else:
                    self._metrics["denied"] += 1
                
                return PolicyDecision(
                    allowed=allowed,
                    policy_path=policy_path,
                    evaluation_time_ms=eval_time,
                    reason=reason,
                    bindings=bindings
                )
            else:
                self._metrics["denied"] += 1
                return PolicyDecision(
                    allowed=False,
                    policy_path=policy_path,
                    evaluation_time_ms=eval_time,
                    error=f"HTTP {response.status_code}: {response.text}"
                )
                
        except Exception as e:
            eval_time = (time.time() - start_time) * 1000
            self._metrics["evaluations"] += 1
            self._metrics["denied"] += 1
            
            return PolicyDecision(
                allowed=False,
                policy_path=policy_path,
                evaluation_time_ms=eval_time,
                error=str(e)
            )
    
    def evaluate_trust_boundary(
        self,
        subject_id: str,
        subject_type: str,
        resource: str,
        action: str,
        edge_node_id: str = "edge-node-1",
        trust_score: float = 0.7
    ) -> PolicyDecision:
        """
        Evaluate ZT-AISDLC trust boundary policy.
        
        This is the main policy used in the experiments.
        """
        input_data = {
            "subject": {
                "subject_id": subject_id,
                "subject_type": subject_type,
                "trust_score": trust_score,
                "edge_node_id": edge_node_id,
                "capabilities": ["CAP-CODE-GEN", "CAP-ART-READ"],
            },
            "resource": resource,
            "action": action,
            "context": {
                "edge_node_id": edge_node_id,
                "timestamp": time.time(),
            }
        }
        
        return self.evaluate("zt_aisdlc/trust_boundary/allow", input_data)
    
    def evaluate_subject_access(
        self,
        subject_id: str,
        required_capability: str
    ) -> PolicyDecision:
        """Evaluate if subject has required capability."""
        input_data = {
            "subject_id": subject_id,
            "required_capability": required_capability,
        }
        
        return self.evaluate("zt_aisdlc/subjects/has_capability", input_data)
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get policy evaluation metrics."""
        avg_time = (
            self._metrics["total_time_ms"] / self._metrics["evaluations"]
            if self._metrics["evaluations"] > 0 else 0
        )
        
        return {
            "total_evaluations": self._metrics["evaluations"],
            "allowed": self._metrics["allowed"],
            "denied": self._metrics["denied"],
            "avg_evaluation_time_ms": avg_time,
            "allow_rate": (
                self._metrics["allowed"] / self._metrics["evaluations"] * 100
                if self._metrics["evaluations"] > 0 else 0
            ),
        }
    
    def reset_metrics(self):
        """Reset metrics."""
        self._metrics = {
            "evaluations": 0,
            "total_time_ms": 0.0,
            "allowed": 0,
            "denied": 0,
        }
    
    def close(self):
        """Close HTTP client."""
        self.client.close()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


if __name__ == "__main__":
    # Test OPA client
    client = OPAClient()
    
    if client.health_check():
        print("OPA is healthy!")
        
        # Test trust boundary policy
        decision = client.evaluate_trust_boundary(
            subject_id="test-user",
            subject_type="human",
            resource="/api/v1/generate",
            action="POST"
        )
        print(f"Policy decision: {decision}")
    else:
        print("OPA is not available. Start Docker services first.")
