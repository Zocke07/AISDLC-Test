"""
ZT-AISDLC OPA Policy Client
============================
Client for communicating with Open Policy Agent (OPA) for policy decisions.
"""

import httpx
import structlog
from typing import Dict, Any, Optional
from models import PolicyDecisionResponse

logger = structlog.get_logger()


class OPAPolicyClient:
    """
    Client for Open Policy Agent policy evaluation.
    Implements the Policy Decision Point (PDP) interface.
    """
    
    def __init__(self, opa_endpoint: str, timeout: float = 5.0):
        self.opa_endpoint = opa_endpoint.rstrip('/')
        self.timeout = timeout
        self._client = httpx.AsyncClient(timeout=timeout)
        logger.info("OPA client initialized", endpoint=opa_endpoint)
    
    async def evaluate_policy(
        self,
        policy_path: str,
        input_data: Dict[str, Any]
    ) -> PolicyDecisionResponse:
        """
        Evaluate a policy against OPA.
        
        Args:
            policy_path: OPA policy path (e.g., "zt_aisdlc/trust_boundary/allow")
            input_data: Input data for policy evaluation
            
        Returns:
            PolicyDecisionResponse with decision and reason
        """
        url = f"{self.opa_endpoint}/v1/data/{policy_path}"
        
        try:
            response = await self._client.post(
                url,
                json={"input": input_data}
            )
            response.raise_for_status()
            
            result = response.json()
            
            # OPA returns {"result": true/false} or {"result": {"allowed": ..., "reason": ...}}
            if "result" in result:
                if isinstance(result["result"], bool):
                    return PolicyDecisionResponse(
                        allowed=result["result"],
                        reason="Policy evaluation completed",
                        confidence=1.0
                    )
                elif isinstance(result["result"], dict):
                    return PolicyDecisionResponse(
                        allowed=result["result"].get("allowed", False),
                        reason=result["result"].get("reason", ""),
                        confidence=result["result"].get("confidence", 1.0)
                    )
            
            # Default deny if unexpected response
            logger.warning("Unexpected OPA response format", response=result)
            return PolicyDecisionResponse(
                allowed=False,
                reason="Unexpected policy response format",
                confidence=0.0
            )
            
        except httpx.HTTPStatusError as e:
            logger.error("OPA request failed", 
                        status_code=e.response.status_code,
                        url=url)
            return PolicyDecisionResponse(
                allowed=False,
                reason=f"Policy service error: {e.response.status_code}",
                confidence=0.0
            )
        except httpx.RequestError as e:
            logger.error("OPA connection failed", error=str(e), url=url)
            # Fail closed - deny if OPA unavailable
            return PolicyDecisionResponse(
                allowed=False,
                reason="Policy service unavailable - fail closed",
                confidence=0.0
            )
    
    async def get_policy(self, policy_path: str) -> Optional[Dict[str, Any]]:
        """Retrieve a policy definition from OPA."""
        url = f"{self.opa_endpoint}/v1/policies/{policy_path}"
        
        try:
            response = await self._client.get(url)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error("Failed to retrieve policy", error=str(e))
            return None
    
    async def health_check(self) -> bool:
        """Check if OPA is healthy."""
        try:
            response = await self._client.get(f"{self.opa_endpoint}/health")
            return response.status_code == 200
        except Exception:
            return False
    
    async def close(self):
        """Close the HTTP client."""
        await self._client.aclose()
