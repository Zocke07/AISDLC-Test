"""
ZT-AISDLC Gateway Configuration
================================
Environment-based configuration for federated edge deployment.
"""

import os
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Node Identification
    NODE_ID: str = os.getenv("NODE_ID", "local-dev")
    NODE_TYPE: str = os.getenv("NODE_TYPE", "edge")  # "cloud" or "edge"
    EDGE_RESOURCE_TIER: str = os.getenv("EDGE_RESOURCE_TIER", "medium")  # "high", "medium", "low"
    
    # Service Endpoints
    OPA_ENDPOINT: str = os.getenv("OPA_ENDPOINT", "http://localhost:8181")
    OLLAMA_ENDPOINT: str = os.getenv("OLLAMA_ENDPOINT", "http://localhost:11434")
    ELASTICSEARCH_HOST: str = os.getenv("ELASTICSEARCH_HOST", "http://localhost:9200")
    
    # Database Configuration
    POSTGRES_HOST: str = os.getenv("POSTGRES_HOST", "localhost")
    POSTGRES_PORT: int = int(os.getenv("POSTGRES_PORT", "5432"))
    POSTGRES_DB: str = os.getenv("POSTGRES_DB", "zt_metadata")
    POSTGRES_USER: str = os.getenv("POSTGRES_USER", "zt_admin")
    POSTGRES_PASSWORD: str = os.getenv("POSTGRES_PASSWORD", "zt_secure_password_2026")
    
    # AI Model Configuration
    DEFAULT_MODEL: str = os.getenv("DEFAULT_MODEL", "llama3:8b-instruct-q4_K_M")
    MAX_TOKENS_DEFAULT: int = int(os.getenv("MAX_TOKENS_DEFAULT", "2048"))
    TEMPERATURE_DEFAULT: float = float(os.getenv("TEMPERATURE_DEFAULT", "0.7"))
    
    # Security Thresholds
    MIN_TRUST_SCORE_FOR_CODE_GEN: float = float(os.getenv("MIN_TRUST_SCORE_FOR_CODE_GEN", "0.5"))
    MIN_TRUST_SCORE_FOR_DEPLOYMENT: float = float(os.getenv("MIN_TRUST_SCORE_FOR_DEPLOYMENT", "0.8"))
    MAX_PROMPT_LENGTH: int = int(os.getenv("MAX_PROMPT_LENGTH", "10000"))
    
    # Rate Limiting
    RATE_LIMIT_REQUESTS_PER_MINUTE: int = int(os.getenv("RATE_LIMIT_REQUESTS_PER_MINUTE", "100"))
    
    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    AUDIT_RETENTION_DAYS: int = int(os.getenv("AUDIT_RETENTION_DAYS", "365"))
    
    # Cryptographic Settings
    HASH_ALGORITHM: str = "sha256"
    SIGNATURE_ALGORITHM: str = "ed25519"
    
    @property
    def database_url(self) -> str:
        """Construct PostgreSQL connection URL."""
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
    
    @property
    def sync_database_url(self) -> str:
        """Construct synchronous PostgreSQL connection URL."""
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
    
    class Config:
        env_file = ".env"
        case_sensitive = True
