"""
Docker Service Manager for ZT-AISDLC Experiments
=================================================
Manages Docker containers for the federated edge laboratory.
"""

import subprocess
import time
import json
from dataclasses import dataclass
from typing import Dict, List, Optional, Any
from pathlib import Path
from enum import Enum

import httpx


class ServiceStatus(Enum):
    """Docker service status."""
    RUNNING = "running"
    STOPPED = "stopped"
    STARTING = "starting"
    ERROR = "error"
    NOT_FOUND = "not_found"


@dataclass
class ServiceHealth:
    """Health status of a service."""
    name: str
    status: ServiceStatus
    container_id: Optional[str] = None
    port: Optional[int] = None
    endpoint: Optional[str] = None
    response_time_ms: Optional[float] = None
    error: Optional[str] = None


# Service configurations
SERVICES = {
    "cloud-postgres": {
        "port": 5432,
        "health_check": "tcp",
    },
    "cloud-opa": {
        "port": 8181,
        "health_check": "http",
        "health_endpoint": "/health",
    },
    "cloud-elasticsearch": {
        "port": 9200,
        "health_check": "http",
        "health_endpoint": "/_cluster/health",
    },
    "cloud-gateway": {
        "port": 8000,
        "health_check": "http",
        "health_endpoint": "/health",
    },
    "edge-gateway-1": {
        "port": 8001,
        "health_check": "http",
        "health_endpoint": "/health",
    },
    "edge-gateway-2": {
        "port": 8002,
        "health_check": "http",
        "health_endpoint": "/health",
    },
    "edge-gateway-3": {
        "port": 8003,
        "health_check": "http",
        "health_endpoint": "/health",
    },
    "edge-ollama-1": {
        "port": 11434,
        "health_check": "http",
        "health_endpoint": "/api/tags",
    },
    "edge-ollama-2": {
        "port": 11435,
        "health_check": "http",
        "health_endpoint": "/api/tags",
    },
    "edge-ollama-3": {
        "port": 11436,
        "health_check": "http",
        "health_endpoint": "/api/tags",
    },
}


class DockerServiceManager:
    """Manages Docker services for experiments."""
    
    def __init__(
        self,
        compose_file: str = "infrastructure/docker-compose.yml",
        project_name: str = "zt-aisdlc"
    ):
        # Resolve compose file relative to experiment_main directory
        experiment_main_dir = Path(__file__).parent.parent
        self.compose_file = (experiment_main_dir / compose_file).resolve()
        self.project_name = project_name
        self.base_url = "http://localhost"
    
    def _run_docker_compose(self, *args) -> subprocess.CompletedProcess:
        """Run docker-compose command."""
        cmd = [
            "docker-compose",
            "-f", str(self.compose_file),
            "-p", self.project_name,
            *args
        ]
        return subprocess.run(cmd, capture_output=True, text=True)
    
    def start_services(self, services: Optional[List[str]] = None) -> bool:
        """Start Docker services."""
        print("\n" + "=" * 60)
        print("Starting Docker Services")
        print("=" * 60)
        
        if services:
            result = self._run_docker_compose("up", "-d", *services)
        else:
            result = self._run_docker_compose("up", "-d")
        
        if result.returncode != 0:
            print(f"Error starting services: {result.stderr}")
            return False
        
        print("Services started. Waiting for health checks...")
        return self.wait_for_services(timeout=120)
    
    def stop_services(self) -> bool:
        """Stop all Docker services."""
        print("\nStopping Docker services...")
        result = self._run_docker_compose("down")
        return result.returncode == 0
    
    def get_service_status(self, service_name: str) -> ServiceHealth:
        """Get status of a specific service."""
        config = SERVICES.get(service_name)
        if not config:
            return ServiceHealth(
                name=service_name,
                status=ServiceStatus.NOT_FOUND,
                error=f"Unknown service: {service_name}"
            )
        
        # Check container status
        result = subprocess.run(
            ["docker", "ps", "-q", "-f", f"name={service_name}"],
            capture_output=True,
            text=True
        )
        
        if not result.stdout.strip():
            return ServiceHealth(
                name=service_name,
                status=ServiceStatus.STOPPED,
                port=config["port"]
            )
        
        container_id = result.stdout.strip()
        
        # Check health endpoint
        if config["health_check"] == "http":
            endpoint = config.get("health_endpoint", "/health")
            url = f"{self.base_url}:{config['port']}{endpoint}"
            
            try:
                start_time = time.time()
                response = httpx.get(url, timeout=5.0)
                response_time = (time.time() - start_time) * 1000
                
                if response.status_code < 500:
                    return ServiceHealth(
                        name=service_name,
                        status=ServiceStatus.RUNNING,
                        container_id=container_id,
                        port=config["port"],
                        endpoint=url,
                        response_time_ms=response_time
                    )
                else:
                    return ServiceHealth(
                        name=service_name,
                        status=ServiceStatus.ERROR,
                        container_id=container_id,
                        port=config["port"],
                        error=f"HTTP {response.status_code}"
                    )
            except Exception as e:
                return ServiceHealth(
                    name=service_name,
                    status=ServiceStatus.STARTING,
                    container_id=container_id,
                    port=config["port"],
                    error=str(e)
                )
        else:
            # TCP check
            import socket
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(2)
                result = sock.connect_ex(('localhost', config["port"]))
                sock.close()
                
                if result == 0:
                    return ServiceHealth(
                        name=service_name,
                        status=ServiceStatus.RUNNING,
                        container_id=container_id,
                        port=config["port"]
                    )
                else:
                    return ServiceHealth(
                        name=service_name,
                        status=ServiceStatus.STARTING,
                        container_id=container_id,
                        port=config["port"]
                    )
            except Exception as e:
                return ServiceHealth(
                    name=service_name,
                    status=ServiceStatus.ERROR,
                    container_id=container_id,
                    port=config["port"],
                    error=str(e)
                )
    
    def get_all_status(self) -> Dict[str, ServiceHealth]:
        """Get status of all services."""
        return {name: self.get_service_status(name) for name in SERVICES}
    
    def wait_for_services(
        self,
        services: Optional[List[str]] = None,
        timeout: int = 120
    ) -> bool:
        """Wait for services to be healthy."""
        target_services = services or list(SERVICES.keys())
        start_time = time.time()
        
        while (time.time() - start_time) < timeout:
            all_healthy = True
            
            for service in target_services:
                status = self.get_service_status(service)
                if status.status != ServiceStatus.RUNNING:
                    all_healthy = False
                    break
            
            if all_healthy:
                print(f"\n✓ All {len(target_services)} services are healthy!")
                return True
            
            # Print progress
            elapsed = int(time.time() - start_time)
            print(f"\rWaiting for services... {elapsed}s / {timeout}s", end="", flush=True)
            time.sleep(5)
        
        print(f"\n✗ Timeout waiting for services")
        return False
    
    def print_status(self):
        """Print status of all services."""
        print("\n" + "=" * 60)
        print("Docker Service Status")
        print("=" * 60)
        
        statuses = self.get_all_status()
        
        for name, health in statuses.items():
            status_icon = {
                ServiceStatus.RUNNING: "✓",
                ServiceStatus.STOPPED: "✗",
                ServiceStatus.STARTING: "○",
                ServiceStatus.ERROR: "!",
                ServiceStatus.NOT_FOUND: "?"
            }.get(health.status, "?")
            
            status_str = f"{status_icon} {name:25} {health.status.value:10}"
            if health.response_time_ms:
                status_str += f" ({health.response_time_ms:.1f}ms)"
            if health.error:
                status_str += f" - {health.error}"
            print(status_str)
        
        print("=" * 60)


def check_services_health(required_services: Optional[List[str]] = None) -> bool:
    """Quick check if required services are healthy."""
    manager = DockerServiceManager()
    
    if required_services is None:
        required_services = [
            "cloud-opa",
            "cloud-postgres",
            "cloud-gateway",
            "edge-gateway-1",
            "edge-ollama-1",
        ]
    
    for service in required_services:
        status = manager.get_service_status(service)
        if status.status != ServiceStatus.RUNNING:
            return False
    
    return True


if __name__ == "__main__":
    # Test service status
    manager = DockerServiceManager()
    manager.print_status()
