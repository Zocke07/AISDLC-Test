"""
ZT-AISDLC Data Models
======================
Pydantic models for Zero Trust AI SDLC framework.
"""

from datetime import datetime
from typing import Optional, Dict, Any, List
from pydantic import BaseModel, Field
from enum import Enum


# =============================================================================
# ENUMS
# =============================================================================

class SubjectType(str, Enum):
    HUMAN = "human"
    AI_AGENT = "ai_agent"
    SERVICE = "service"
    SYSTEM = "system"


class ArtifactType(str, Enum):
    REQUIREMENTS = "requirements"
    DESIGN = "design"
    GENERATED_CODE = "generated_code"
    TEST_CASE = "test_case"
    DEPLOYMENT_CONFIG = "deployment_config"
    SECURITY_REPORT = "security_report"


class TrustBoundaryPhase(str, Enum):
    REQUIREMENTS = "requirements"
    DESIGN = "design"
    IMPLEMENTATION = "implementation"
    VERIFICATION = "verification"
    DEPLOYMENT = "deployment"


# =============================================================================
# SUBJECT MODELS
# =============================================================================

class Subject(BaseModel):
    """Represents an authenticated entity in the ZT-AISDLC system."""
    subject_id: str = Field(..., description="Unique identifier for the subject")
    subject_type: str = Field(default="human", description="Type: human, ai_agent, service")
    capabilities: List[str] = Field(default_factory=list, description="Granted capabilities")
    trust_score: float = Field(default=0.5, ge=0.0, le=1.0, description="Current trust score")
    edge_node_id: Optional[str] = Field(None, description="Associated edge node")
    authenticated_at: Optional[datetime] = Field(None, description="Authentication timestamp")
    metadata: Dict[str, Any] = Field(default_factory=dict)


# =============================================================================
# ARTIFACT MODELS
# =============================================================================

class Artifact(BaseModel):
    """Represents a versioned artifact in the SDLC."""
    artifact_id: str = Field(..., pattern=r"^ART-[A-Z]{3}-[A-Z0-9]{8}$")
    artifact_type: str
    content_hash: str = Field(..., description="SHA-256 hash of content")
    creator_subject_id: str
    created_at: datetime
    edge_node_origin: str
    trust_score_at_creation: float
    signature: Optional[str] = None
    parent_artifact_id: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)


class ArtifactCreateRequest(BaseModel):
    """Request to create a new artifact."""
    artifact_type: str
    content: str
    metadata: Dict[str, Any] = Field(default_factory=dict)


# =============================================================================
# POLICY DECISION MODELS
# =============================================================================

class PolicyDecisionRequest(BaseModel):
    """Request for policy evaluation."""
    subject: Subject
    resource: str = Field(..., description="Resource being accessed")
    action: str = Field(..., description="Action being performed")
    context: Dict[str, Any] = Field(default_factory=dict)


class PolicyDecisionResponse(BaseModel):
    """Response from policy evaluation."""
    allowed: bool
    reason: str = ""
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)
    audit_reference: Optional[str] = None
    latency_ms: Optional[float] = None


class TrustBoundaryDecision(BaseModel):
    """Result of trust boundary verification."""
    allowed: bool
    boundary_id: str
    subject_id: str
    latency_ms: float
    warnings: List[str] = Field(default_factory=list)


# =============================================================================
# CODE GENERATION MODELS
# =============================================================================

class CodeGenerationRequest(BaseModel):
    """Request for AI code generation."""
    prompt: str = Field(..., max_length=10000, description="Code generation prompt")
    model: Optional[str] = Field(None, description="Specific model to use")
    max_tokens: int = Field(default=2048, ge=1, le=8192)
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    context_files: List[str] = Field(default_factory=list, description="Related files for context")
    metadata: Dict[str, Any] = Field(default_factory=dict)


class CodeGenerationResponse(BaseModel):
    """Response from code generation."""
    request_id: str
    generated_code: str
    artifact_id: str
    content_hash: str
    signature: str
    model_used: str
    generation_time_ms: float
    total_latency_ms: float
    trust_score: float
    audit_reference: str


# =============================================================================
# INTEGRITY VERIFICATION MODELS
# =============================================================================

class IntegrityVerificationRequest(BaseModel):
    """Request to verify artifact integrity."""
    artifact_id: str
    content: str = Field(..., description="Content to verify against stored hash")
    verify_chain: bool = Field(default=True, description="Also verify hash chain integrity")


class IntegrityVerificationResponse(BaseModel):
    """Response from integrity verification."""
    artifact_id: str
    integrity_valid: bool
    hash_valid: bool
    signature_valid: bool
    chain_valid: bool
    verification_time_ms: float
    audit_reference: str


# =============================================================================
# AUDIT LOG MODELS
# =============================================================================

class AuditLogEntry(BaseModel):
    """Immutable audit log entry with hash chain reference."""
    entry_id: str
    timestamp: datetime
    subject_id: str
    action: str
    resource: str
    decision: bool
    latency_ms: float
    edge_node_id: str
    hash_chain_ref: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)


class HashChainEntry(BaseModel):
    """Entry in the cryptographic hash chain."""
    index: int
    timestamp: datetime
    data_hash: str
    previous_hash: str
    hash: str


# =============================================================================
# VALIDATION MODELS
# =============================================================================

class ValidationResult(BaseModel):
    """Result of input validation."""
    valid: bool
    errors: List[str] = Field(default_factory=list)
    warnings: List[str] = Field(default_factory=list)


class PromptInjectionCheck(BaseModel):
    """Result of prompt injection detection."""
    detected: bool
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)
    pattern_matched: Optional[str] = None
    sanitized_input: Optional[str] = None
