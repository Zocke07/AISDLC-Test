"""
ZT-AISDLC API Gateway - Main Application
=========================================
Zero Trust enforcement for federated edge AI systems.

This is the core API Gateway implementing:
- Policy Decision Point (PDP) integration with OPA
- Cryptographic artifact integrity verification
- Trust boundary enforcement
- Audit logging with hash-chain integrity

Master's Thesis: Integrating Zero-Trust Principles into AI SDLC
"""

import os
import hashlib
import time
import uuid
from datetime import datetime, timezone
from typing import Optional, Dict, Any, List
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request, Depends, Header, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from prometheus_fastapi_instrumentator import Instrumentator
import structlog
import httpx

from config import Settings
from models import (
    Subject, Artifact, AuditLogEntry, TrustBoundaryDecision,
    CodeGenerationRequest, CodeGenerationResponse,
    IntegrityVerificationRequest, IntegrityVerificationResponse,
    PolicyDecisionRequest, PolicyDecisionResponse
)
from security import (
    CryptographicVerifier, HashChainAuditLog, 
    InputValidator, TrustScoreCalculator
)
from policy_client import OPAPolicyClient
from database import DatabaseManager
from audit_logger import ElasticsearchAuditLogger
from ollama_client import OllamaClient
from metrics import MetricsCollector

# Configure structured logging
structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.UnicodeDecoder(),
        structlog.processors.JSONRenderer()
    ],
    wrapper_class=structlog.stdlib.BoundLogger,
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
)

logger = structlog.get_logger()

# Global settings and services
settings = Settings()
db_manager: Optional[DatabaseManager] = None
policy_client: Optional[OPAPolicyClient] = None
audit_logger: Optional[ElasticsearchAuditLogger] = None
ollama_client: Optional[OllamaClient] = None
hash_chain: Optional[HashChainAuditLog] = None
metrics: Optional[MetricsCollector] = None
crypto_verifier: Optional[CryptographicVerifier] = None
input_validator: Optional[InputValidator] = None
trust_calculator: Optional[TrustScoreCalculator] = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager - initializes and cleans up resources."""
    global db_manager, policy_client, audit_logger, ollama_client
    global hash_chain, metrics, crypto_verifier, input_validator, trust_calculator
    
    logger.info("Starting ZT-AISDLC Gateway", 
                node_id=settings.NODE_ID, 
                node_type=settings.NODE_TYPE)
    
    # Initialize components
    db_manager = DatabaseManager(settings)
    await db_manager.initialize()
    
    policy_client = OPAPolicyClient(settings.OPA_ENDPOINT)
    audit_logger = ElasticsearchAuditLogger(settings.ELASTICSEARCH_HOST)
    ollama_client = OllamaClient(settings.OLLAMA_ENDPOINT, settings.DEFAULT_MODEL)
    hash_chain = HashChainAuditLog()
    metrics = MetricsCollector(settings.NODE_ID)
    crypto_verifier = CryptographicVerifier()
    input_validator = InputValidator()
    trust_calculator = TrustScoreCalculator()
    
    logger.info("ZT-AISDLC Gateway initialized successfully")
    
    yield
    
    # Cleanup
    logger.info("Shutting down ZT-AISDLC Gateway")
    if db_manager:
        await db_manager.close()


# Create FastAPI application
app = FastAPI(
    title="ZT-AISDLC API Gateway",
    description="Zero Trust enforcement gateway for federated edge AI SDLC",
    version="2.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Prometheus metrics instrumentation
Instrumentator().instrument(app).expose(app)


# =============================================================================
# DEPENDENCY INJECTION
# =============================================================================

async def get_subject_from_token(
    authorization: Optional[str] = Header(None),
    x_subject_id: Optional[str] = Header(None)
) -> Subject:
    """Extract and validate subject identity from request headers."""
    if not authorization and not x_subject_id:
        raise HTTPException(
            status_code=401,
            detail="Authentication required - provide Authorization header or X-Subject-ID"
        )
    
    subject_id = x_subject_id or "anonymous"
    
    # In production, validate JWT token and extract claims
    # For experiment, we use simplified subject identification
    return Subject(
        subject_id=subject_id,
        subject_type="ai_agent" if "ai-" in subject_id.lower() else "human",
        capabilities=["CAP-CODE-GEN", "CAP-ART-READ", "CAP-ART-WRITE"],
        trust_score=0.7,  # Default trust score
        edge_node_id=settings.NODE_ID
    )


async def verify_trust_boundary(
    request: Request,
    subject: Subject = Depends(get_subject_from_token)
) -> TrustBoundaryDecision:
    """Verify request against trust boundary policy."""
    start_time = time.time()
    
    # Build policy decision request
    policy_request = PolicyDecisionRequest(
        subject=subject,
        resource=request.url.path,
        action=request.method,
        context={
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "edge_node_id": settings.NODE_ID,
            "client_ip": request.client.host if request.client else "unknown"
        }
    )
    
    # Query OPA for policy decision
    try:
        decision = await policy_client.evaluate_policy(
            policy_path="zt_aisdlc/trust_boundary/allow",
            input_data=policy_request.model_dump()
        )
    except Exception as e:
        logger.error("Policy evaluation failed", error=str(e))
        # Fail closed - deny on policy error
        decision = PolicyDecisionResponse(
            allowed=False,
            reason="Policy evaluation unavailable - fail closed",
            confidence=0.0
        )
    
    # Calculate latency
    latency_ms = (time.time() - start_time) * 1000
    metrics.record_policy_evaluation(latency_ms, decision.allowed)
    
    if not decision.allowed:
        # Log denial and raise exception
        await audit_logger.log_denial(
            subject=subject,
            resource=request.url.path,
            action=request.method,
            reason=decision.reason
        )
        raise HTTPException(
            status_code=403,
            detail=f"Access denied: {decision.reason}"
        )
    
    return TrustBoundaryDecision(
        allowed=decision.allowed,
        boundary_id=f"BND-{request.url.path.split('/')[2].upper()[:3]}-001" if len(request.url.path.split('/')) > 2 else "BND-GEN-001",
        subject_id=subject.subject_id,
        latency_ms=latency_ms
    )


# =============================================================================
# HEALTH & STATUS ENDPOINTS
# =============================================================================

@app.get("/health")
async def health_check():
    """Health check endpoint for container orchestration."""
    return {
        "status": "healthy",
        "node_id": settings.NODE_ID,
        "node_type": settings.NODE_TYPE,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/status")
async def status():
    """Detailed status endpoint for monitoring."""
    return {
        "node_id": settings.NODE_ID,
        "node_type": settings.NODE_TYPE,
        "resource_tier": settings.EDGE_RESOURCE_TIER,
        "model": settings.DEFAULT_MODEL,
        "hash_chain_length": hash_chain.chain_length if hash_chain else 0,
        "uptime_seconds": time.time() - app.state.start_time if hasattr(app.state, 'start_time') else 0,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


# =============================================================================
# TRUST BOUNDARY ENFORCEMENT ENDPOINTS
# =============================================================================

@app.post("/api/v1/boundary/evaluate")
async def evaluate_trust_boundary(
    request: PolicyDecisionRequest,
    background_tasks: BackgroundTasks,
    subject: Subject = Depends(get_subject_from_token)
) -> PolicyDecisionResponse:
    """
    Evaluate a request against trust boundary policies.
    This is the core Policy Enforcement Point (PEP).
    """
    start_time = time.time()
    request_id = str(uuid.uuid4())
    
    # Validate input
    validation_result = input_validator.validate_policy_request(request)
    if not validation_result.valid:
        raise HTTPException(status_code=400, detail=validation_result.errors)
    
    # Query OPA
    decision = await policy_client.evaluate_policy(
        policy_path="zt_aisdlc/trust_boundary/allow",
        input_data=request.model_dump()
    )
    
    latency_ms = (time.time() - start_time) * 1000
    
    # Create audit log entry with hash chain
    audit_entry = AuditLogEntry(
        entry_id=request_id,
        timestamp=datetime.now(timezone.utc),
        subject_id=subject.subject_id,
        action="boundary_evaluation",
        resource=request.resource,
        decision=decision.allowed,
        latency_ms=latency_ms,
        edge_node_id=settings.NODE_ID
    )
    
    # Add to hash chain (cryptographic integrity)
    chain_entry = hash_chain.add_entry(audit_entry.model_dump())
    audit_entry.hash_chain_ref = chain_entry.hash
    
    # Background task for async audit logging
    background_tasks.add_task(audit_logger.log_entry, audit_entry)
    
    return PolicyDecisionResponse(
        allowed=decision.allowed,
        reason=decision.reason,
        confidence=decision.confidence,
        audit_reference=request_id,
        latency_ms=latency_ms
    )


# =============================================================================
# CODE GENERATION WITH ZERO TRUST
# =============================================================================

@app.post("/api/v1/generate/code")
async def generate_code(
    request: CodeGenerationRequest,
    background_tasks: BackgroundTasks,
    subject: Subject = Depends(get_subject_from_token),
    boundary: TrustBoundaryDecision = Depends(verify_trust_boundary)
) -> CodeGenerationResponse:
    """
    Generate code using local AI model with Zero Trust enforcement.
    
    This endpoint demonstrates the full ZT-AISDLC pipeline:
    1. Subject authentication & authorization
    2. Trust boundary verification
    3. Input validation (prompt injection detection)
    4. AI model invocation
    5. Output validation & signing
    6. Cryptographic audit logging
    """
    start_time = time.time()
    request_id = str(uuid.uuid4())
    
    logger.info("Code generation request", 
                request_id=request_id,
                subject=subject.subject_id,
                prompt_length=len(request.prompt))
    
    # Step 1: Validate input for prompt injection
    injection_check = input_validator.detect_prompt_injection(request.prompt)
    if injection_check.detected:
        # Log attack attempt
        await audit_logger.log_security_event(
            event_type="prompt_injection_detected",
            subject=subject,
            details={"prompt": request.prompt[:500], "confidence": injection_check.confidence}
        )
        raise HTTPException(
            status_code=400,
            detail=f"Potential prompt injection detected: {injection_check.pattern_matched}"
        )
    
    # Step 2: Calculate dynamic trust score
    dynamic_trust = trust_calculator.calculate(
        subject=subject,
        action="code_generation",
        context={"prompt_length": len(request.prompt), "model": request.model}
    )
    
    if dynamic_trust < settings.MIN_TRUST_SCORE_FOR_CODE_GEN:
        raise HTTPException(
            status_code=403,
            detail=f"Trust score {dynamic_trust:.2f} below threshold {settings.MIN_TRUST_SCORE_FOR_CODE_GEN}"
        )
    
    # Step 3: Generate code via Ollama
    model = request.model or settings.DEFAULT_MODEL
    generation_start = time.time()
    
    try:
        generated_code = await ollama_client.generate(
            prompt=request.prompt,
            model=model,
            max_tokens=request.max_tokens,
            temperature=request.temperature
        )
        generation_time_ms = (time.time() - generation_start) * 1000
    except Exception as e:
        logger.error("Code generation failed", error=str(e), request_id=request_id)
        raise HTTPException(status_code=500, detail="Code generation failed")
    
    # Step 4: Create signed artifact
    artifact = Artifact(
        artifact_id=f"ART-COD-{uuid.uuid4().hex[:8].upper()}",
        artifact_type="generated_code",
        content_hash=crypto_verifier.hash_content(generated_code),
        creator_subject_id=subject.subject_id,
        created_at=datetime.now(timezone.utc),
        edge_node_origin=settings.NODE_ID,
        trust_score_at_creation=dynamic_trust
    )
    
    # Sign the artifact
    artifact.signature = crypto_verifier.sign_artifact(artifact)
    
    # Step 5: Store artifact reference
    await db_manager.store_artifact(artifact)
    
    total_latency_ms = (time.time() - start_time) * 1000
    
    # Step 6: Audit logging with hash chain
    audit_entry = AuditLogEntry(
        entry_id=request_id,
        timestamp=datetime.now(timezone.utc),
        subject_id=subject.subject_id,
        action="code_generation",
        resource=artifact.artifact_id,
        decision=True,
        latency_ms=total_latency_ms,
        edge_node_id=settings.NODE_ID,
        metadata={
            "model": model,
            "generation_time_ms": generation_time_ms,
            "trust_score": dynamic_trust,
            "content_hash": artifact.content_hash
        }
    )
    
    chain_entry = hash_chain.add_entry(audit_entry.model_dump())
    audit_entry.hash_chain_ref = chain_entry.hash
    
    background_tasks.add_task(audit_logger.log_entry, audit_entry)
    
    # Record metrics
    metrics.record_code_generation(generation_time_ms, total_latency_ms, model)
    
    return CodeGenerationResponse(
        request_id=request_id,
        generated_code=generated_code,
        artifact_id=artifact.artifact_id,
        content_hash=artifact.content_hash,
        signature=artifact.signature,
        model_used=model,
        generation_time_ms=generation_time_ms,
        total_latency_ms=total_latency_ms,
        trust_score=dynamic_trust,
        audit_reference=chain_entry.hash
    )


# =============================================================================
# ARTIFACT INTEGRITY VERIFICATION
# =============================================================================

@app.post("/api/v1/artifacts/verify")
async def verify_artifact_integrity(
    request: IntegrityVerificationRequest,
    background_tasks: BackgroundTasks,
    subject: Subject = Depends(get_subject_from_token)
) -> IntegrityVerificationResponse:
    """
    Verify the integrity of an artifact using cryptographic signatures.
    
    This implements the federated hash-chain verification for
    cross-node artifact integrity (Research Question RQ3).
    """
    start_time = time.time()
    request_id = str(uuid.uuid4())
    
    # Retrieve artifact metadata
    artifact = await db_manager.get_artifact(request.artifact_id)
    if not artifact:
        raise HTTPException(status_code=404, detail="Artifact not found")
    
    # Verify content hash
    computed_hash = crypto_verifier.hash_content(request.content)
    hash_valid = computed_hash == artifact.content_hash
    
    # Verify signature
    signature_valid = crypto_verifier.verify_signature(
        artifact=artifact,
        signature=artifact.signature
    )
    
    # Check hash chain integrity
    chain_valid = True
    if request.verify_chain:
        chain_valid = hash_chain.verify_chain()
    
    verification_time_ms = (time.time() - start_time) * 1000
    
    overall_valid = hash_valid and signature_valid and chain_valid
    
    # Audit log
    audit_entry = AuditLogEntry(
        entry_id=request_id,
        timestamp=datetime.now(timezone.utc),
        subject_id=subject.subject_id,
        action="integrity_verification",
        resource=request.artifact_id,
        decision=overall_valid,
        latency_ms=verification_time_ms,
        edge_node_id=settings.NODE_ID,
        metadata={
            "hash_valid": hash_valid,
            "signature_valid": signature_valid,
            "chain_valid": chain_valid
        }
    )
    
    chain_entry = hash_chain.add_entry(audit_entry.model_dump())
    background_tasks.add_task(audit_logger.log_entry, audit_entry)
    
    return IntegrityVerificationResponse(
        artifact_id=request.artifact_id,
        integrity_valid=overall_valid,
        hash_valid=hash_valid,
        signature_valid=signature_valid,
        chain_valid=chain_valid,
        verification_time_ms=verification_time_ms,
        audit_reference=chain_entry.hash
    )


# =============================================================================
# FEDERATED TRUST SYNCHRONIZATION
# =============================================================================

@app.post("/api/v1/federation/sync")
async def sync_trust_state(
    background_tasks: BackgroundTasks,
    subject: Subject = Depends(get_subject_from_token)
):
    """
    Synchronize trust state with federated nodes.
    Used for distributed consensus in edge scenarios.
    """
    current_state = {
        "node_id": settings.NODE_ID,
        "hash_chain_head": hash_chain.get_head_hash() if hash_chain else None,
        "chain_length": hash_chain.chain_length if hash_chain else 0,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
    
    return {
        "status": "sync_ready",
        "local_state": current_state
    }


@app.get("/api/v1/audit/chain")
async def get_audit_chain(
    limit: int = 100,
    subject: Subject = Depends(get_subject_from_token)
):
    """
    Export audit chain for verification.
    Implements cryptographic proof of chain of custody.
    """
    entries = hash_chain.get_entries(limit=limit)
    
    return {
        "node_id": settings.NODE_ID,
        "chain_length": hash_chain.chain_length,
        "head_hash": hash_chain.get_head_hash(),
        "entries": entries,
        "chain_valid": hash_chain.verify_chain()
    }


# =============================================================================
# METRICS ENDPOINTS (For Experiment A - Performance Overhead)
# =============================================================================

@app.get("/api/v1/metrics/performance")
async def get_performance_metrics():
    """Get detailed performance metrics for thesis experiments."""
    return metrics.get_summary()


@app.get("/api/v1/metrics/latency/histogram")
async def get_latency_histogram():
    """Get latency distribution for statistical analysis."""
    return metrics.get_latency_histogram()


# =============================================================================
# ERROR HANDLERS
# =============================================================================

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Custom error handler with audit logging."""
    await audit_logger.log_error(
        path=request.url.path,
        method=request.method,
        status_code=exc.status_code,
        detail=exc.detail
    )
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "status_code": exc.status_code,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "node_id": settings.NODE_ID
        }
    )


# Startup event to record start time
@app.on_event("startup")
async def startup_event():
    app.state.start_time = time.time()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
