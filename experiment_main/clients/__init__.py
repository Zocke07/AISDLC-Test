"""
Real Services Module for ZT-AISDLC Thesis Experiments
=====================================================
Connects to actual Docker containers running:
- ZT-AISDLC Gateway (FastAPI)
- OPA Policy Engine
- PostgreSQL Database
- Elasticsearch Audit Log
- Ollama LLM Inference
"""

from .docker_client import (
    DockerServiceManager,
    ServiceStatus,
    check_services_health,
)
from .zt_gateway_client import (
    ZTGatewayClient,
    GatewayResponse,
)
from .opa_client import (
    OPAClient,
    PolicyDecision,
)
from .ollama_client import (
    OllamaClient,
    LLMResponse,
)

__all__ = [
    "DockerServiceManager",
    "ServiceStatus",
    "check_services_health",
    "ZTGatewayClient",
    "GatewayResponse",
    "OPAClient",
    "PolicyDecision",
    "OllamaClient",
    "LLMResponse",
]
