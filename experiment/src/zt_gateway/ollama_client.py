"""
ZT-AISDLC Ollama Client
========================
Client for local AI model inference via Ollama.
"""

import httpx
import structlog
from typing import Optional, Dict, Any, AsyncGenerator

logger = structlog.get_logger()


class OllamaClient:
    """
    Client for Ollama API for local AI model inference.
    Supports code generation with various open-source LLMs.
    """
    
    def __init__(
        self,
        ollama_endpoint: str,
        default_model: str,
        timeout: float = 120.0
    ):
        self.ollama_endpoint = ollama_endpoint.rstrip('/')
        self.default_model = default_model
        self.timeout = timeout
        self._client = httpx.AsyncClient(timeout=timeout)
        logger.info("Ollama client initialized",
                   endpoint=ollama_endpoint,
                   default_model=default_model)
    
    async def generate(
        self,
        prompt: str,
        model: Optional[str] = None,
        max_tokens: int = 2048,
        temperature: float = 0.7,
        system_prompt: Optional[str] = None
    ) -> str:
        """
        Generate text/code using the specified model.
        
        Args:
            prompt: The generation prompt
            model: Model to use (defaults to configured model)
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            system_prompt: Optional system prompt for context
            
        Returns:
            Generated text/code
        """
        model = model or self.default_model
        url = f"{self.ollama_endpoint}/api/generate"
        
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_predict": max_tokens,
                "temperature": temperature
            }
        }
        
        if system_prompt:
            payload["system"] = system_prompt
        
        try:
            response = await self._client.post(url, json=payload)
            response.raise_for_status()
            
            result = response.json()
            generated = result.get("response", "")
            
            logger.info("Code generation completed",
                       model=model,
                       prompt_length=len(prompt),
                       response_length=len(generated))
            
            return generated
            
        except httpx.HTTPStatusError as e:
            logger.error("Ollama generation failed",
                        status_code=e.response.status_code,
                        model=model)
            raise RuntimeError(f"Generation failed: {e.response.status_code}")
        except httpx.RequestError as e:
            logger.error("Ollama connection failed", error=str(e))
            raise RuntimeError(f"Ollama unavailable: {str(e)}")
    
    async def generate_stream(
        self,
        prompt: str,
        model: Optional[str] = None,
        max_tokens: int = 2048,
        temperature: float = 0.7
    ) -> AsyncGenerator[str, None]:
        """
        Generate text/code with streaming response.
        Yields chunks as they are generated.
        """
        model = model or self.default_model
        url = f"{self.ollama_endpoint}/api/generate"
        
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": True,
            "options": {
                "num_predict": max_tokens,
                "temperature": temperature
            }
        }
        
        async with self._client.stream("POST", url, json=payload) as response:
            async for line in response.aiter_lines():
                if line:
                    import json
                    chunk = json.loads(line)
                    if "response" in chunk:
                        yield chunk["response"]
    
    async def chat(
        self,
        messages: list,
        model: Optional[str] = None,
        max_tokens: int = 2048,
        temperature: float = 0.7
    ) -> str:
        """
        Chat completion using the specified model.
        
        Args:
            messages: List of message dicts with 'role' and 'content'
            model: Model to use
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            
        Returns:
            Assistant's response
        """
        model = model or self.default_model
        url = f"{self.ollama_endpoint}/api/chat"
        
        payload = {
            "model": model,
            "messages": messages,
            "stream": False,
            "options": {
                "num_predict": max_tokens,
                "temperature": temperature
            }
        }
        
        try:
            response = await self._client.post(url, json=payload)
            response.raise_for_status()
            
            result = response.json()
            return result.get("message", {}).get("content", "")
            
        except Exception as e:
            logger.error("Chat generation failed", error=str(e))
            raise RuntimeError(f"Chat failed: {str(e)}")
    
    async def list_models(self) -> list:
        """List available models on the Ollama server."""
        url = f"{self.ollama_endpoint}/api/tags"
        
        try:
            response = await self._client.get(url)
            response.raise_for_status()
            result = response.json()
            return result.get("models", [])
        except Exception as e:
            logger.error("Failed to list models", error=str(e))
            return []
    
    async def pull_model(self, model_name: str) -> bool:
        """Pull a model from Ollama registry."""
        url = f"{self.ollama_endpoint}/api/pull"
        
        try:
            response = await self._client.post(
                url,
                json={"name": model_name},
                timeout=600.0  # Model downloads can take time
            )
            response.raise_for_status()
            return True
        except Exception as e:
            logger.error("Failed to pull model", model=model_name, error=str(e))
            return False
    
    async def health_check(self) -> bool:
        """Check if Ollama is healthy."""
        try:
            response = await self._client.get(f"{self.ollama_endpoint}/api/tags")
            return response.status_code == 200
        except Exception:
            return False
    
    async def close(self):
        """Close the HTTP client."""
        await self._client.aclose()
