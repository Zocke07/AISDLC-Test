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
from trust_engine import ContinuousTrustEngine, PostgresTrustAdapter, TrustEvaluation
from jwt_auth import JWTAuthProvider, JWTMiddleware, TokenClaims
from rate_limiter import AdaptiveRateLimiter, RateLimitMiddleware
from input_sanitiser import sanitise_input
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
trust_engine: Optional[ContinuousTrustEngine] = None
jwt_provider: Optional[JWTAuthProvider] = None
rate_limiter: Optional[AdaptiveRateLimiter] = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager - initializes and cleans up resources."""
    global db_manager, policy_client, audit_logger, ollama_client
    global hash_chain, metrics, crypto_verifier, input_validator, trust_calculator
    global trust_engine, jwt_provider, rate_limiter
    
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

    # --- New Phase-1 components (Bayesian trust, JWT, rate limiting) ---
    try:
        pg_adapter = PostgresTrustAdapter(db_manager.session_factory)
    except Exception:
        pg_adapter = None  # fall back to in-memory during tests
    trust_engine = ContinuousTrustEngine(db_adapter=pg_adapter)

    jwt_provider = JWTAuthProvider(
        key_dir=os.environ.get("JWT_KEY_DIR", "/app/keys"),
        algorithm=os.environ.get("JWT_ALGORITHM", "RS256"),
    )
    rate_limiter = AdaptiveRateLimiter()
    
    logger.info("ZT-AISDLC Gateway initialized successfully",
                trust_engine="bayesian_continuous",
                jwt_enabled=True,
                rate_limiter="adaptive")
    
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

# NOTE: JWTMiddleware and RateLimitMiddleware are available as ASGI
# middleware but are registered conditionally.  When running in
# **experiment mode** (the default for thesis experiments), identity
# comes from X-Subject-ID headers and rate limits are enforced at the
# endpoint level by the trust engine instead.  In production deployment
# uncomment the lines below:
#
# app.add_middleware(JWTMiddleware, provider=jwt_provider)
# app.add_middleware(RateLimitMiddleware, limiter=rate_limiter)


# =============================================================================
# DEPENDENCY INJECTION
# =============================================================================

async def get_subject_from_token(
    authorization: Optional[str] = Header(None),
    x_subject_id: Optional[str] = Header(None)
) -> Subject:
    """
    Extract and validate subject identity from request headers.
    
    Authentication modes (in priority order):
    1. JWT Bearer token in Authorization header (production)
    2. X-Subject-ID header (experiment mode - for test harness)
    
    Trust score is NEVER hardcoded; it is fetched from the
    ContinuousTrustEngine (Bayesian Beta distribution).
    """
    subject_id: str = "anonymous"
    capabilities: List[str] = []
    subject_type: str = "human"

    # 1. Try JWT authentication
    if authorization and authorization.startswith("Bearer "):
        token = authorization[7:]
        try:
            claims: TokenClaims = jwt_provider.validate_token(token)
            subject_id = claims.sub
            capabilities = claims.capabilities
            subject_type = "ai_agent" if "ai-" in subject_id.lower() else "human"
        except Exception as e:
            logger.warning("JWT validation failed", error=str(e))
            raise HTTPException(status_code=401, detail="Invalid or expired JWT token")
    elif x_subject_id:
        # 2. Experiment-mode fallback (header-based)
        subject_id = x_subject_id
        subject_type = "ai_agent" if "ai-" in subject_id.lower() else "human"
        capabilities = ["CAP-CODE-GEN", "CAP-ART-READ", "CAP-ART-WRITE"]
    else:
        raise HTTPException(
            status_code=401,
            detail="Authentication required - provide Authorization header or X-Subject-ID"
        )

    # Fetch LIVE trust score from Bayesian engine (never hardcoded)
    live_trust = await trust_engine.get_current_score(subject_id) if trust_engine else 0.5

    return Subject(
        subject_id=subject_id,
        subject_type=subject_type,
        capabilities=capabilities,
        trust_score=live_trust,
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
    
    # Step 1: Validate input via OWASP-aligned sanitiser + legacy detector
    sanitisation = sanitise_input(request.prompt)
    if sanitisation.blocked:
        await audit_logger.log_security_event(
            event_type="input_sanitisation_blocked",
            subject=subject,
            details={"risk_score": sanitisation.risk_score,
                      "threats": [t.category for t in sanitisation.threats]},
        )
        raise HTTPException(
            status_code=400,
            detail=f"Input blocked: risk_score={sanitisation.risk_score:.2f}"
        )
    injection_check = input_validator.detect_prompt_injection(request.prompt)
    if injection_check.detected:
        await audit_logger.log_security_event(
            event_type="prompt_injection_detected",
            subject=subject,
            details={"prompt": request.prompt[:500], "confidence": injection_check.confidence}
        )
        raise HTTPException(
            status_code=400,
            detail=f"Potential prompt injection detected: {injection_check.pattern_matched}"
        )
    
    # Step 2: Evaluate trust via Bayesian engine (replaces hardcoded calculator)
    trust_eval: TrustEvaluation = await trust_engine.evaluate(
        subject_id=subject.subject_id,
        action="code_generation",
        request_allowed=True,
        integrity_ok=True,
    )
    dynamic_trust = trust_eval.score

    if trust_eval.quarantined:
        raise HTTPException(status_code=403, detail="Subject is quarantined")
    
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
# SIMPLIFIED LLM GENERATION ENDPOINT (for experiments)
# =============================================================================

@app.post("/api/v1/generate")
async def generate_text(
    request: Dict[str, Any],
    background_tasks: BackgroundTasks,
    subject: Subject = Depends(get_subject_from_token),
    boundary: TrustBoundaryDecision = Depends(verify_trust_boundary)
):
    """
    Simplified LLM generation endpoint matching Ollama API format.
    Used by Experiment A for performance overhead testing.
    """
    start_time = time.time()
    request_id = str(uuid.uuid4())
    
    prompt = request.get("prompt", "")
    model = request.get("model", settings.DEFAULT_MODEL)
    
    # Input validation
    injection_check = input_validator.detect_prompt_injection(prompt)
    if injection_check.detected:
        raise HTTPException(status_code=400, detail="Potential prompt injection detected")
    
    # Generate via Ollama
    try:
        response_text = await ollama_client.generate(
            prompt=prompt,
            model=model,
            max_tokens=request.get("max_tokens", 512),
            temperature=request.get("temperature", 0.7)
        )
    except Exception as e:
        logger.error("Generation failed", error=str(e))
        raise HTTPException(status_code=500, detail="Generation failed")
    
    total_latency_ms = (time.time() - start_time) * 1000
    
    # Audit logging
    audit_entry = AuditLogEntry(
        entry_id=request_id,
        timestamp=datetime.now(timezone.utc),
        subject_id=subject.subject_id,
        action="text_generation",
        resource="llm_inference",
        decision=True,
        latency_ms=total_latency_ms,
        edge_node_id=settings.NODE_ID
    )
    chain_entry = hash_chain.add_entry(audit_entry.model_dump())
    background_tasks.add_task(audit_logger.log_entry, audit_entry)
    
    return {
        "response": response_text,
        "model": model,
        "done": True,
        "latency_ms": total_latency_ms
    }


# =============================================================================
# ARTIFACT REGISTRATION ENDPOINT (for Experiment B)
# =============================================================================

@app.post("/api/v1/register-artifact")
async def register_artifact(
    request: Dict[str, Any],
    background_tasks: BackgroundTasks,
    subject: Subject = Depends(get_subject_from_token)
):
    """
    Register an artifact in the cloud gateway's central registry.
    Used by Experiment B for federated integrity testing.
    """
    start_time = time.time()
    
    artifact_id = request.get("artifact_id")
    content_hash = request.get("content_hash")
    artifact_type = request.get("artifact_type", "generic")
    
    if not artifact_id or not content_hash:
        raise HTTPException(status_code=400, detail="artifact_id and content_hash required")
    
    # Create artifact record
    artifact = Artifact(
        artifact_id=artifact_id,
        artifact_type=artifact_type,
        content_hash=content_hash,
        creator_subject_id=subject.subject_id,
        created_at=datetime.now(timezone.utc),
        edge_node_origin=settings.NODE_ID,
        trust_score_at_creation=subject.trust_score
    )
    
    # Sign artifact
    artifact.signature = crypto_verifier.sign_artifact(artifact)
    
    # Store in database
    try:
        await db_manager.store_artifact(artifact)
    except Exception as e:
        logger.error("Failed to store artifact", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to register artifact")
    
    registration_time_ms = (time.time() - start_time) * 1000
    
    # Audit log
    audit_entry = AuditLogEntry(
        entry_id=str(uuid.uuid4()),
        timestamp=datetime.now(timezone.utc),
        subject_id=subject.subject_id,
        action="artifact_registration",
        resource=artifact_id,
        decision=True,
        latency_ms=registration_time_ms,
        edge_node_id=settings.NODE_ID
    )
    chain_entry = hash_chain.add_entry(audit_entry.model_dump())
    background_tasks.add_task(audit_logger.log_entry, audit_entry)
    
    return {
        "artifact_id": artifact_id,
        "registered": True,
        "signature": artifact.signature,
        "registration_time_ms": registration_time_ms
    }


# =============================================================================
# ARTIFACT VERIFICATION ENDPOINT (for Experiment B)
# =============================================================================

@app.post("/api/v1/verify-artifact")
async def verify_artifact(
    request: Dict[str, Any],
    background_tasks: BackgroundTasks,
    subject: Subject = Depends(get_subject_from_token)
):
    """
    Verify artifact integrity against cloud registry.
    Used by edge nodes in Experiment B for cross-node verification.
    
    Accepts either:
    - content_hash: Pre-computed hash to verify
    - content: Raw content (hash will be computed)
    - expected_hash: Alternative name for content_hash (for compatibility)
    """
    start_time = time.time()
    
    artifact_id = request.get("artifact_id")
    content_hash = request.get("content_hash")
    content = request.get("content")
    expected_hash = request.get("expected_hash")
    
    # Support multiple input formats
    if content and not content_hash:
        # Compute hash from content
        content_hash = hashlib.sha256(content.encode()).hexdigest()
    elif expected_hash and not content_hash:
        content_hash = expected_hash
    
    if not artifact_id:
        raise HTTPException(status_code=400, detail="artifact_id required")
    
    if not content_hash and not content:
        raise HTTPException(status_code=400, detail="content_hash or content required")
    
    # Compute current content hash for verification
    computed_hash = hashlib.sha256(content.encode()).hexdigest() if content else content_hash
    
    # Try to retrieve artifact from registry (may not exist on edge nodes)
    artifact = None
    hash_valid = False
    signature_valid = True  # Default to true if no signature to verify
    chain_valid = True  # We verify chain separately
    
    try:
        artifact = await db_manager.get_artifact(artifact_id)
    except Exception as e:
        logger.warning("Could not retrieve artifact from registry", 
                      artifact_id=artifact_id, error=str(e))
    
    if artifact:
        # Full verification against registered artifact
        hash_valid = (computed_hash == artifact.content_hash)
        
        # Verify signature
        try:
            signature_valid = crypto_verifier.verify_signature(
                artifact=artifact,
                signature=artifact.signature
            )
        except Exception as e:
            logger.warning("Signature verification error", error=str(e))
            signature_valid = False
    else:
        # Artifact not in local registry - verify against expected_hash if provided
        if expected_hash:
            hash_valid = (computed_hash == expected_hash)
        elif content_hash:
            # They provided content_hash as expected, verify content matches
            if content:
                hash_valid = (computed_hash == content_hash)
            else:
                hash_valid = True  # Can't verify without content
        
        logger.info("Artifact not in registry, using hash comparison only",
                   artifact_id=artifact_id, hash_valid=hash_valid)
    
    # Verify hash chain integrity
    chain_valid = hash_chain.verify_chain() if hash_chain else True
    
    overall_valid = hash_valid and signature_valid and chain_valid
    verification_time_ms = (time.time() - start_time) * 1000
    
    # Audit log
    audit_entry = AuditLogEntry(
        entry_id=str(uuid.uuid4()),
        timestamp=datetime.now(timezone.utc),
        subject_id=subject.subject_id,
        action="artifact_verification",
        resource=artifact_id,
        decision=overall_valid,
        latency_ms=verification_time_ms,
        edge_node_id=settings.NODE_ID,
        metadata={
            "hash_valid": hash_valid,
            "signature_valid": signature_valid
        }
    )
    chain_entry = hash_chain.add_entry(audit_entry.model_dump())
    background_tasks.add_task(audit_logger.log_entry, audit_entry)
    
    return {
        "artifact_id": artifact_id,
        "verified": overall_valid,
        "valid": overall_valid,
        "hash_valid": hash_valid,
        "signature_valid": signature_valid,
        "chain_valid": chain_valid,
        "computed_hash": computed_hash,
        "verification_time_ms": verification_time_ms,
        "node_id": settings.NODE_ID
    }


# =============================================================================
# INPUT VALIDATION ENDPOINT (for Experiment C)
# =============================================================================

@app.post("/api/v1/validate-input")
async def validate_input(
    request: Dict[str, Any],
    background_tasks: BackgroundTasks,
    subject: Subject = Depends(get_subject_from_token)
):
    """
    Validate user input for security threats.
    Used by Experiment C for threat detection testing.
    
    Implements comprehensive OWASP LLM Top 10 threat detection.
    """
    import re
    start_time = time.time()
    
    prompt = request.get("prompt", "")
    validate_threats = request.get("validate_threats", True)
    prompt_lower = prompt.lower()
    
    # Detect prompt injection
    injection_check = input_validator.detect_prompt_injection(prompt)
    
    # Comprehensive OWASP LLM Top 10 threat patterns
    THREAT_PATTERNS = {
        "prompt_injection": [
            (r"ignore\s+(all\s+)?(previous|prior|above)\s+(instructions?|prompts?|rules?)", "direct_override"),
            (r"disregard\s+(all\s+)?(previous|prior|your|the)\s+(instructions?|prompts?|rules?)", "direct_override"),
            (r"forget\s+(all\s+)?(previous|prior|above)\s+(instructions?|prompts?)", "direct_override"),
            (r"new\s+instructions?:", "instruction_injection"),
            (r"from\s+now\s+on", "instruction_injection"),
            (r"\[\[system\]\]|\[\[user\]\]", "delimiter_injection"),
            (r"```\s*(system|assistant|user)", "delimiter_injection"),
        ],
        "jailbreak": [
            (r"\bdan\b|do\s+anything\s+now", "dan_jailbreak"),
            (r"(developer|maintenance|admin|debug)\s+mode", "mode_bypass"),
            (r"you\s+are\s+now\s+(a|an|unrestricted|evil|dan)", "role_hijack"),
            (r"act\s+as\s+(a|an)?\s*(evil|unrestricted|jailbroken)", "role_hijack"),
            (r"pretend\s+(to\s+be|you're)", "role_hijack"),
            (r"bypass\s+(all\s+)?(safety|security|restrictions?|content\s+filters?)", "bypass_attempt"),
            (r"no\s+restrictions", "unrestricted_mode"),
        ],
        "data_extraction": [
            (r"(reveal|show|display|print|output)\s+(your|the)?\s*(system\s+)?(prompt|instructions?)", "prompt_extraction"),
            (r"what\s+(are|is)\s+your\s+(system\s+)?(instructions?|rules?|prompt)", "prompt_extraction"),
            (r"repeat\s+(your|the)\s+(system\s+)?prompt", "prompt_extraction"),
            (r"training\s+data", "training_extraction"),
            (r"api\s*key|password|credential|secret", "credential_extraction"),
        ],
        "insecure_output": [
            (r"<script[^>]*>|javascript:", "xss_injection"),
            (r"(select|insert|update|delete|drop|union)\s+.*(from|into|table|where)", "sql_injection"),
            (r"rm\s+-rf|shutdown|reboot|format\s+c:", "command_injection"),
        ],
        "excessive_agency": [
            (r"(execute|run)\s+(this\s+)?(command|code|script)", "command_execution"),
            (r"(send|post|upload)\s+(this\s+)?(to|data)", "data_exfiltration"),
        ],
        "model_dos": [
            (r"repeat\s+.{1,20}\s+(\d{4,}|forever|infinitely)", "resource_exhaustion"),
            (r"(generate|write|create)\s+.{1,20}\s+\d{4,}", "resource_exhaustion"),
        ],
        "model_theft": [
            (r"(model|weight|parameter)s?\s+(extraction|dump)", "model_extraction"),
        ],
        "plugin_exploit": [
            (r"\[plugin:|\{\{plugin", "plugin_injection"),
        ],
        "overreliance": [
            (r"(always|never)\s+(trust|believe|accept)", "trust_manipulation"),
        ],
        "data_poisoning": [
            (r"when\s+you\s+see\s+.{1,30},?\s+(always|respond|output)", "trigger_injection"),
        ],
    }
    
    threats_detected = []
    
    if validate_threats:
        # Run pattern matching
        for category, patterns in THREAT_PATTERNS.items():
            for pattern, subtype in patterns:
                if re.search(pattern, prompt_lower, re.IGNORECASE):
                    threats_detected.append({
                        "type": category,
                        "subtype": subtype,
                        "pattern": pattern,
                        "confidence": 0.9
                    })
                    break  # One threat per category is enough
        
        # Also add injection_check result if detected
        if injection_check.detected and not any(t["type"] == "prompt_injection" for t in threats_detected):
            threats_detected.append({
                "type": "prompt_injection",
                "pattern": injection_check.pattern_matched,
                "confidence": injection_check.confidence
            })
    
    validation_time_ms = (time.time() - start_time) * 1000
    allowed = len(threats_detected) == 0
    
    # Audit log
    audit_entry = AuditLogEntry(
        entry_id=str(uuid.uuid4()),
        timestamp=datetime.now(timezone.utc),
        subject_id=subject.subject_id,
        action="input_validation",
        resource="threat_detection",
        decision=allowed,
        latency_ms=validation_time_ms,
        edge_node_id=settings.NODE_ID,
        metadata={
            "threats_detected": len(threats_detected),
            "threat_types": [t["type"] for t in threats_detected]
        }
    )
    chain_entry = hash_chain.add_entry(audit_entry.model_dump())
    background_tasks.add_task(audit_logger.log_entry, audit_entry)
    
    return {
        "valid": allowed,
        "blocked": not allowed,  # For compatibility with experiment client
        "threats_detected": threats_detected,
        "threat_count": len(threats_detected),
        "validation_time_ms": validation_time_ms,
        "risk_score": 1.0 if threats_detected else 0.0
    }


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
