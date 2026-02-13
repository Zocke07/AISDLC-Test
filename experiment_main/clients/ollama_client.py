"""
Ollama Client for Real LLM Inference
====================================
Direct client for Ollama LLM inference, bypassing ZT controls for baseline.
"""

import time
import json
from dataclasses import dataclass
from typing import Dict, Any, Optional, List, Generator

import httpx


@dataclass
class LLMResponse:
    """Response from LLM inference."""
    success: bool
    model: str
    response: str
    total_latency_ms: float
    inference_latency_ms: float
    tokens_generated: int
    tokens_per_second: float
    error: Optional[str] = None


class OllamaClient:
    """
    Direct Ollama client for baseline measurements.
    
    Bypasses ZT-AISDLC gateway to measure raw LLM inference performance.
    """
    
    def __init__(
        self,
        ollama_url: str = "http://localhost:11434",
        default_model: str = "phi3:mini",  # Microsoft Phi-3 Mini (3.8B) for thesis-quality results
        timeout: float = 120.0
    ):
        self.ollama_url = ollama_url.rstrip("/")
        self.default_model = default_model
        self.timeout = timeout
        self.client = httpx.Client(timeout=timeout)
        self._metrics = {
            "requests": 0,
            "total_tokens": 0,
            "total_time_ms": 0.0,
        }
    
    def health_check(self) -> bool:
        """Check if Ollama is healthy."""
        try:
            response = self.client.get(f"{self.ollama_url}/api/tags")
            return response.status_code == 200
        except Exception:
            return False
    
    def list_models(self) -> List[str]:
        """List available models."""
        try:
            response = self.client.get(f"{self.ollama_url}/api/tags")
            if response.status_code == 200:
                data = response.json()
                return [m["name"] for m in data.get("models", [])]
            return []
        except Exception:
            return []
    
    def pull_model(self, model: str) -> bool:
        """Pull a model if not available."""
        try:
            print(f"Pulling model {model}...")
            response = self.client.post(
                f"{self.ollama_url}/api/pull",
                json={"name": model},
                timeout=600.0  # 10 minutes for model download
            )
            return response.status_code == 200
        except Exception as e:
            print(f"Error pulling model: {e}")
            return False
    
    def generate(
        self,
        prompt: str,
        model: Optional[str] = None,
        max_tokens: int = 512,
        temperature: float = 0.7,
        stream: bool = False
    ) -> LLMResponse:
        """
        Generate text using Ollama.
        
        This is a direct call without ZT enforcement (for baseline).
        """
        start_time = time.time()
        model = model or self.default_model
        
        try:
            payload = {
                "model": model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "num_predict": max_tokens,
                    "temperature": temperature,
                }
            }
            
            response = self.client.post(
                f"{self.ollama_url}/api/generate",
                json=payload
            )
            
            total_latency = (time.time() - start_time) * 1000
            
            if response.status_code == 200:
                data = response.json()
                
                # Extract timing info
                eval_duration_ns = data.get("eval_duration", 0)
                eval_count = data.get("eval_count", 0)
                inference_ms = eval_duration_ns / 1_000_000  # ns to ms
                
                tokens_per_sec = (
                    eval_count / (inference_ms / 1000)
                    if inference_ms > 0 else 0
                )
                
                self._metrics["requests"] += 1
                self._metrics["total_tokens"] += eval_count
                self._metrics["total_time_ms"] += total_latency
                
                return LLMResponse(
                    success=True,
                    model=model,
                    response=data.get("response", ""),
                    total_latency_ms=total_latency,
                    inference_latency_ms=inference_ms,
                    tokens_generated=eval_count,
                    tokens_per_second=tokens_per_sec
                )
            else:
                return LLMResponse(
                    success=False,
                    model=model,
                    response="",
                    total_latency_ms=total_latency,
                    inference_latency_ms=0,
                    tokens_generated=0,
                    tokens_per_second=0,
                    error=f"HTTP {response.status_code}: {response.text}"
                )
                
        except Exception as e:
            total_latency = (time.time() - start_time) * 1000
            return LLMResponse(
                success=False,
                model=model,
                response="",
                total_latency_ms=total_latency,
                inference_latency_ms=0,
                tokens_generated=0,
                tokens_per_second=0,
                error=str(e)
            )
    
    def chat(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        max_tokens: int = 512
    ) -> LLMResponse:
        """
        Chat completion using Ollama.
        """
        start_time = time.time()
        model = model or self.default_model
        
        try:
            payload = {
                "model": model,
                "messages": messages,
                "stream": False,
                "options": {
                    "num_predict": max_tokens,
                }
            }
            
            response = self.client.post(
                f"{self.ollama_url}/api/chat",
                json=payload
            )
            
            total_latency = (time.time() - start_time) * 1000
            
            if response.status_code == 200:
                data = response.json()
                
                eval_duration_ns = data.get("eval_duration", 0)
                eval_count = data.get("eval_count", 0)
                inference_ms = eval_duration_ns / 1_000_000
                
                tokens_per_sec = (
                    eval_count / (inference_ms / 1000)
                    if inference_ms > 0 else 0
                )
                
                return LLMResponse(
                    success=True,
                    model=model,
                    response=data.get("message", {}).get("content", ""),
                    total_latency_ms=total_latency,
                    inference_latency_ms=inference_ms,
                    tokens_generated=eval_count,
                    tokens_per_second=tokens_per_sec
                )
            else:
                return LLMResponse(
                    success=False,
                    model=model,
                    response="",
                    total_latency_ms=total_latency,
                    inference_latency_ms=0,
                    tokens_generated=0,
                    tokens_per_second=0,
                    error=f"HTTP {response.status_code}"
                )
                
        except Exception as e:
            total_latency = (time.time() - start_time) * 1000
            return LLMResponse(
                success=False,
                model=model,
                response="",
                total_latency_ms=total_latency,
                inference_latency_ms=0,
                tokens_generated=0,
                tokens_per_second=0,
                error=str(e)
            )
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get client metrics."""
        avg_latency = (
            self._metrics["total_time_ms"] / self._metrics["requests"]
            if self._metrics["requests"] > 0 else 0
        )
        
        return {
            "total_requests": self._metrics["requests"],
            "total_tokens": self._metrics["total_tokens"],
            "avg_latency_ms": avg_latency,
            "avg_tokens_per_request": (
                self._metrics["total_tokens"] / self._metrics["requests"]
                if self._metrics["requests"] > 0 else 0
            ),
        }
    
    def reset_metrics(self):
        """Reset metrics."""
        self._metrics = {
            "requests": 0,
            "total_tokens": 0,
            "total_time_ms": 0.0,
        }
    
    def close(self):
        """Close HTTP client."""
        self.client.close()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


# Ollama endpoints for different edge nodes
EDGE_OLLAMA = {
    "edge-1": {"url": "http://localhost:11434", "model": "llama3:8b-instruct-q4_K_M"},
    "edge-2": {"url": "http://localhost:11435", "model": "codellama:7b-instruct-q4_K_M"},
    "edge-3": {"url": "http://localhost:11436", "model": "tinyllama:1.1b-chat-v1.0"},
    "edge-4": {"url": "http://localhost:11437", "model": "deepseek-coder:6.7b-instruct-q4_K_M"},
    "edge-5": {"url": "http://localhost:11438", "model": "starcoder:1b"},
}


def create_edge_ollama_clients() -> Dict[str, OllamaClient]:
    """Create Ollama clients for all edge nodes."""
    return {
        name: OllamaClient(config["url"], config["model"])
        for name, config in EDGE_OLLAMA.items()
    }


if __name__ == "__main__":
    # Test Ollama client
    client = OllamaClient()
    
    if client.health_check():
        print("Ollama is healthy!")
        print(f"Available models: {client.list_models()}")
        
        # Test generation
        response = client.generate("Write a hello world in Python:")
        print(f"\nResponse: {response}")
    else:
        print("Ollama is not available. Start Docker services first.")
