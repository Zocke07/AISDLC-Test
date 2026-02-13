"""
ZT-AISDLC Framework Loader
===========================
Loads and validates framework YAML definitions for thesis experiments.

This module bridges the gap between the framework's YAML specifications
and the runtime experiment code, ensuring the thesis demonstrates
proper utilization of the framework's security governance model.

Framework Components:
- Subjects: Identity definitions with capabilities and trust attributes
- Trust Boundaries: SDLC phase policies with entry/exit requirements
- Threat Model: Taxonomy of threats and mitigation controls
- Artifact Schema: Security envelope structure for all artifacts
"""

import os
import yaml
from pathlib import Path
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional
from datetime import datetime


# =============================================================================
# FRAMEWORK PATHS
# =============================================================================

# Base path for framework definitions (relative to experiment_main)
FRAMEWORK_ROOT = Path(__file__).parent.parent.parent

PATHS = {
    "subjects": FRAMEWORK_ROOT / "subjects",
    "trust_boundaries": FRAMEWORK_ROOT / "trust-boundaries",
    "threat_model": FRAMEWORK_ROOT / "threat-model",
    "artifacts": FRAMEWORK_ROOT / "artifacts",
    "api_specs": FRAMEWORK_ROOT / "api-specifications",
}


# =============================================================================
# SUBJECT DEFINITIONS
# =============================================================================

@dataclass
class Capability:
    """Subject capability from framework definition."""
    capability_id: str
    resource_type: str
    actions: List[str]
    scope: Dict[str, Any]
    constraints: Dict[str, Any]
    security_rationale: str


@dataclass
class SubjectDefinition:
    """Subject definition loaded from YAML framework."""
    subject_id: str
    subject_type: str
    classification: str
    version: str
    description: str
    
    # Identity configuration
    identity_type: str
    verification_method: str
    public_key_algorithm: str
    credential_lifetime: str
    
    # Capabilities
    capabilities: List[Capability] = field(default_factory=list)
    
    # Trust attributes
    initial_trust_score: float = 0.0
    max_trust_score: float = 1.0
    trust_attributes: Dict[str, Any] = field(default_factory=dict)
    
    # Metadata
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    # Security constraints
    prohibited_actions: List[str] = field(default_factory=list)
    
    def get_capability_ids(self) -> List[str]:
        """Get list of capability IDs for this subject."""
        return [cap.capability_id for cap in self.capabilities]
    
    def has_capability(self, capability_id: str) -> bool:
        """Check if subject has a specific capability."""
        return capability_id in self.get_capability_ids()


# =============================================================================
# TRUST BOUNDARY DEFINITIONS
# =============================================================================

@dataclass
class TrustBoundaryDefinition:
    """Trust boundary definition loaded from YAML framework."""
    boundary_id: str
    name: str
    phase: str
    security_level: str
    version: str
    description: str
    
    # Enforcement configuration
    enforcement_mode: str  # "strict" or "permissive"
    fallback_behavior: str  # "deny" or "allow"
    
    # Entry policy
    entry_requirements: Dict[str, Any] = field(default_factory=dict)
    
    # Exit policy
    exit_requirements: Dict[str, Any] = field(default_factory=dict)
    
    # Audit requirements
    audit_events: List[str] = field(default_factory=list)
    
    # Metadata
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def get_minimum_trust_score(self, subject_type: str) -> float:
        """Get minimum trust score required for a subject type to enter."""
        for req in self.entry_requirements.get("subject_requirements", []):
            if req.get("subject_type") == subject_type:
                return req.get("minimum_trust_score", 0.5)
        return 0.5  # Default
    
    def get_required_capabilities(self, subject_type: str) -> List[str]:
        """Get required capabilities for a subject type."""
        for req in self.entry_requirements.get("subject_requirements", []):
            if req.get("subject_type") == subject_type:
                return req.get("required_capabilities", [])
        return []


# =============================================================================
# THREAT MODEL DEFINITIONS
# =============================================================================

@dataclass
class ThreatDefinition:
    """Threat definition from threat taxonomy."""
    threat_id: str
    name: str
    category: str  # STRIDE category
    description: str
    affected_components: List[str]
    attack_vectors: List[str]
    impact: str  # "critical", "high", "medium", "low"
    likelihood: str
    
    # OWASP LLM mapping (if applicable)
    owasp_llm_mapping: Optional[str] = None


@dataclass  
class MitigationControl:
    """Mitigation control from mitigation catalog."""
    control_id: str
    name: str
    description: str
    mitigates: List[str]  # List of threat IDs
    implementation: List[str]
    verification_method: str


@dataclass
class ThreatModel:
    """Complete threat model loaded from YAML."""
    taxonomy_id: str
    version: str
    
    # STRIDE threats
    threats: Dict[str, List[ThreatDefinition]] = field(default_factory=dict)
    
    # Mitigation controls
    mitigations: List[MitigationControl] = field(default_factory=list)
    
    def get_threats_by_category(self, category: str) -> List[ThreatDefinition]:
        """Get threats in a specific STRIDE category."""
        return self.threats.get(category, [])
    
    def get_mitigation_for_threat(self, threat_id: str) -> List[MitigationControl]:
        """Get mitigations that address a specific threat."""
        return [m for m in self.mitigations if threat_id in m.mitigates]
    
    def get_all_threats(self) -> List[ThreatDefinition]:
        """Get all threats across all categories."""
        all_threats = []
        for threats in self.threats.values():
            all_threats.extend(threats)
        return all_threats


# =============================================================================
# ARTIFACT SCHEMA DEFINITIONS
# =============================================================================

@dataclass
class ArtifactTypeDefinition:
    """Artifact type from schema."""
    artifact_type: str
    phase: str
    security_role: str
    trust_level: str


@dataclass
class ArtifactSchema:
    """Artifact schema loaded from YAML."""
    schema_id: str
    version: str
    
    # Artifact types and their security roles
    artifact_types: List[ArtifactTypeDefinition] = field(default_factory=list)
    
    # Required fields for security envelope
    required_metadata_fields: List[str] = field(default_factory=list)
    required_security_fields: List[str] = field(default_factory=list)
    
    # Integrity requirements
    hash_algorithm: str = "SHA-256"
    signature_algorithm: str = "Ed25519"
    
    def get_artifact_type(self, type_name: str) -> Optional[ArtifactTypeDefinition]:
        """Get artifact type definition by name."""
        for art_type in self.artifact_types:
            if art_type.artifact_type == type_name:
                return art_type
        return None


# =============================================================================
# API SECURITY SCHEMA DEFINITIONS
# =============================================================================

@dataclass
class APIEndpointSecurity:
    """Security specification for an API endpoint."""
    api_id: str
    endpoint: str
    method: str
    security_level: str
    
    # Authentication requirements
    auth_required: bool = True
    auth_methods: List[str] = field(default_factory=list)
    
    # Authorization requirements
    required_capabilities: List[str] = field(default_factory=list)
    minimum_trust_score: float = 0.5  # Access threshold (NOT initial score; subjects start at 0.0)
    
    # Rate limiting
    rate_limit_enabled: bool = True
    rate_limit: str = "100/minute"


@dataclass
class APISecuritySchema:
    """API security schema loaded from YAML."""
    schema_id: str
    version: str
    
    # Transport security
    tls_required: bool = True
    min_tls_version: str = "TLS 1.3"
    
    # Default security settings
    default_auth_methods: List[str] = field(default_factory=list)
    default_min_trust_score: float = 0.5  # Access threshold (NOT initial score; subjects start at 0.0)
    
    # Endpoint specifications
    endpoints: List[APIEndpointSecurity] = field(default_factory=list)
    
    def get_endpoint_security(self, endpoint: str, method: str) -> Optional[APIEndpointSecurity]:
        """Get security spec for an endpoint."""
        for ep in self.endpoints:
            if ep.endpoint == endpoint and ep.method == method:
                return ep
        return None


# =============================================================================
# FRAMEWORK LOADER
# =============================================================================

class FrameworkLoader:
    """
    Loads ZT-AISDLC framework definitions from YAML files.
    
    This is the bridge between the thesis framework specifications
    and the experimental implementation.
    
    Loads:
    - Subject definitions (subjects/*.yaml)
    - Trust boundary definitions (trust-boundaries/*.yaml)
    - Threat model and mitigations (threat-model/*.yaml)
    - Artifact schema (artifacts/artifact-schema.yaml)
    - API security schema (api-specifications/api-security-schema.yaml)
    """
    
    def __init__(self, framework_root: Optional[Path] = None):
        self.framework_root = framework_root or FRAMEWORK_ROOT
        self._subjects: Dict[str, SubjectDefinition] = {}
        self._boundaries: Dict[str, TrustBoundaryDefinition] = {}
        self._threat_model: Optional[ThreatModel] = None
        self._artifact_schema: Optional[ArtifactSchema] = None
        self._api_schema: Optional[APISecuritySchema] = None
        self._loaded = False
    
    def load_all(self) -> None:
        """Load all framework definitions."""
        self.load_subjects()
        self.load_trust_boundaries()
        self.load_threat_model()
        self.load_artifact_schema()
        self.load_api_security_schema()
        self._loaded = True
    
    def load_subjects(self) -> Dict[str, SubjectDefinition]:
        """Load all subject definitions from YAML files."""
        subjects_path = self.framework_root / "subjects"
        
        if not subjects_path.exists():
            raise FileNotFoundError(f"Subjects directory not found: {subjects_path}")
        
        for yaml_file in subjects_path.glob("*-subject.yaml"):
            with open(yaml_file, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
            
            if not data or 'subject' not in data:
                continue
            
            subj = data['subject']
            identity = data.get('identity', {})
            trust = data.get('trust_attributes', {})
            constraints = data.get('security_constraints', {})
            
            # Parse capabilities
            capabilities = []
            for cap_data in data.get('capabilities', []):
                cap = Capability(
                    capability_id=cap_data.get('capability_id', ''),
                    resource_type=cap_data.get('resource_type', ''),
                    actions=cap_data.get('actions', []),
                    scope=cap_data.get('scope', {}),
                    constraints=cap_data.get('constraints', {}),
                    security_rationale=cap_data.get('security_rationale', '')
                )
                capabilities.append(cap)
            
            subject_def = SubjectDefinition(
                subject_id=subj.get('id', ''),
                subject_type=subj.get('type', ''),
                classification=subj.get('classification', ''),
                version=subj.get('version', ''),
                description=subj.get('description', ''),
                identity_type=identity.get('identity_type', ''),
                verification_method=identity.get('verification_method', ''),
                public_key_algorithm=identity.get('public_key_algorithm', ''),
                credential_lifetime=identity.get('credential_lifetime', ''),
                capabilities=capabilities,
                initial_trust_score=trust.get('initial_trust_score', 0.0),
                max_trust_score=trust.get('max_trust_score', 1.0),
                trust_attributes=trust,
                metadata=data.get('metadata', {}),
                prohibited_actions=constraints.get('prohibited_actions', [])
            )
            
            self._subjects[subj.get('type', '')] = subject_def
        
        return self._subjects
    
    def load_trust_boundaries(self) -> Dict[str, TrustBoundaryDefinition]:
        """Load all trust boundary definitions from YAML files."""
        boundaries_path = self.framework_root / "trust-boundaries"
        
        if not boundaries_path.exists():
            raise FileNotFoundError(f"Trust boundaries directory not found: {boundaries_path}")
        
        for yaml_file in boundaries_path.glob("*-boundary.yaml"):
            with open(yaml_file, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
            
            if not data or 'boundary' not in data:
                continue
            
            bnd = data['boundary']
            enf = data.get('enforcement', {})
            entry = data.get('entry_policy', {})
            exit_pol = data.get('exit_policy', {})
            audit = data.get('audit_requirements', {})
            
            boundary_def = TrustBoundaryDefinition(
                boundary_id=bnd.get('id', ''),
                name=bnd.get('name', ''),
                phase=bnd.get('phase', ''),
                security_level=bnd.get('security_level', ''),
                version=bnd.get('version', ''),
                description=bnd.get('description', ''),
                enforcement_mode=enf.get('mode', 'strict'),
                fallback_behavior=enf.get('fallback_behavior', 'deny'),
                entry_requirements=entry,
                exit_requirements=exit_pol,
                audit_events=audit.get('auditable_events', []),
                metadata=data.get('metadata', {})
            )
            
            self._boundaries[bnd.get('phase', '')] = boundary_def
        
        return self._boundaries
    
    def load_threat_model(self) -> ThreatModel:
        """Load threat taxonomy and mitigation catalog."""
        threat_path = self.framework_root / "threat-model"
        
        if not threat_path.exists():
            raise FileNotFoundError(f"Threat model directory not found: {threat_path}")
        
        # Load threat taxonomy
        taxonomy_file = threat_path / "threat-taxonomy.yaml"
        threats_by_category: Dict[str, List[ThreatDefinition]] = {}
        taxonomy_id = ""
        version = ""
        
        if taxonomy_file.exists():
            with open(taxonomy_file, 'r', encoding='utf-8') as f:
                tax_data = yaml.safe_load(f)
            
            metadata = tax_data.get('metadata', {})
            taxonomy_id = metadata.get('taxonomy_id', '')
            version = metadata.get('version', '')
            
            # Parse STRIDE threats
            stride = tax_data.get('stride_threats', {})
            for category, cat_data in stride.items():
                threats_by_category[category] = []
                for t in cat_data.get('threats', []):
                    threat = ThreatDefinition(
                        threat_id=t.get('threat_id', ''),
                        name=t.get('name', ''),
                        category=category,
                        description=t.get('description', ''),
                        affected_components=t.get('affected_components', []),
                        attack_vectors=t.get('attack_vectors', []),
                        impact=t.get('impact', ''),
                        likelihood=t.get('likelihood', ''),
                        owasp_llm_mapping=t.get('owasp_llm_mapping')
                    )
                    threats_by_category[category].append(threat)
        
        # Load mitigation catalog
        mitigation_file = threat_path / "mitigation-catalog.yaml"
        mitigations: List[MitigationControl] = []
        
        if mitigation_file.exists():
            with open(mitigation_file, 'r', encoding='utf-8') as f:
                mit_data = yaml.safe_load(f)
            
            for m in mit_data.get('mitigation_controls', []):
                mitigation = MitigationControl(
                    control_id=m.get('control_id', ''),
                    name=m.get('name', ''),
                    description=m.get('description', ''),
                    mitigates=m.get('mitigates', []),
                    implementation=m.get('implementation', []),
                    verification_method=m.get('verification_method', '')
                )
                mitigations.append(mitigation)
        
        self._threat_model = ThreatModel(
            taxonomy_id=taxonomy_id,
            version=version,
            threats=threats_by_category,
            mitigations=mitigations
        )
        
        return self._threat_model
    
    def load_artifact_schema(self) -> ArtifactSchema:
        """Load artifact schema from YAML."""
        artifact_path = self.framework_root / "artifacts" / "artifact-schema.yaml"
        
        if not artifact_path.exists():
            # Return default schema if file not found
            return ArtifactSchema(
                schema_id="default",
                version="1.0.0",
                artifact_types=[],
                required_metadata_fields=["artifact_id", "artifact_type", "version", "created_by"],
                required_security_fields=["content_hash", "signature"]
            )
        
        with open(artifact_path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
        
        # Extract artifact types from schema
        artifact_types = []
        props = data.get('properties', {})
        metadata_props = props.get('artifact_metadata', {}).get('properties', {})
        
        if 'artifact_type' in metadata_props:
            type_enum = metadata_props['artifact_type'].get('enum', [])
            phase_mapping = {
                'PRD': 'requirements', 'FRD': 'requirements', 'THREAT_IDENTIFICATION': 'requirements',
                'SRD': 'design', 'THREAT_MODEL': 'design', 'API_SPECIFICATION': 'design',
                'CODE_ARTIFACT': 'implementation', 'SECURITY_TEST_SUITE': 'implementation',
                'VERIFICATION_REPORT': 'verification', 'SECURITY_ATTESTATION': 'verification',
                'DEPLOYMENT_MANIFEST': 'deployment', 'DEPLOYMENT_RECORD': 'deployment'
            }
            for art_type in type_enum:
                artifact_types.append(ArtifactTypeDefinition(
                    artifact_type=art_type,
                    phase=phase_mapping.get(art_type, 'unknown'),
                    security_role='trust_anchor',
                    trust_level='high'
                ))
        
        self._artifact_schema = ArtifactSchema(
            schema_id=data.get('$id', 'zt-aisdlc/artifact-schema'),
            version="1.0.0",
            artifact_types=artifact_types,
            required_metadata_fields=data.get('required', []),
            required_security_fields=['integrity', 'signatures', 'audit_binding'],
            hash_algorithm="SHA-256",
            signature_algorithm="Ed25519"
        )
        
        return self._artifact_schema
    
    def load_api_security_schema(self) -> APISecuritySchema:
        """Load API security schema from YAML."""
        api_path = self.framework_root / "api-specifications" / "api-security-schema.yaml"
        
        if not api_path.exists():
            # Return default schema if file not found
            return APISecuritySchema(
                schema_id="default",
                version="1.0.0",
                default_auth_methods=["bearer_token"],
                default_min_trust_score=0.5
            )
        
        with open(api_path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
        
        # Extract security defaults from schema
        props = data.get('properties', {})
        sec_spec = props.get('security_specification', {}).get('properties', {})
        
        # Get transport settings
        transport = sec_spec.get('transport', {}).get('properties', {})
        min_tls = transport.get('min_tls_version', {}).get('enum', ['TLS 1.3'])
        
        # Get auth settings
        auth_props = sec_spec.get('authorization', {}).get('properties', {})
        min_trust = auth_props.get('minimum_trust_score', {}).get('minimum', 0.5)
        
        self._api_schema = APISecuritySchema(
            schema_id=data.get('$id', 'zt-aisdlc/api-security-schema'),
            version="1.0.0",
            tls_required=True,
            min_tls_version=min_tls[-1] if min_tls else "TLS 1.3",
            default_auth_methods=["bearer_token", "mutual_tls"],
            default_min_trust_score=min_trust,
            endpoints=[]
        )
        
        return self._api_schema
    
    # =========================================================================
    # ACCESSORS
    # =========================================================================
    
    def get_subject(self, subject_type: str) -> Optional[SubjectDefinition]:
        """Get subject definition by type."""
        if not self._subjects:
            self.load_subjects()
        return self._subjects.get(subject_type)
    
    def get_all_subjects(self) -> Dict[str, SubjectDefinition]:
        """Get all subject definitions."""
        if not self._subjects:
            self.load_subjects()
        return self._subjects
    
    def get_boundary(self, phase: str) -> Optional[TrustBoundaryDefinition]:
        """Get trust boundary by phase."""
        if not self._boundaries:
            self.load_trust_boundaries()
        return self._boundaries.get(phase)
    
    def get_all_boundaries(self) -> Dict[str, TrustBoundaryDefinition]:
        """Get all trust boundary definitions."""
        if not self._boundaries:
            self.load_trust_boundaries()
        return self._boundaries
    
    def get_threat_model(self) -> ThreatModel:
        """Get the complete threat model."""
        if not self._threat_model:
            self.load_threat_model()
        return self._threat_model
    
    def get_artifact_schema(self) -> ArtifactSchema:
        """Get the artifact schema."""
        if not self._artifact_schema:
            self.load_artifact_schema()
        return self._artifact_schema
    
    def get_api_security_schema(self) -> APISecuritySchema:
        """Get the API security schema."""
        if not self._api_schema:
            self.load_api_security_schema()
        return self._api_schema
    
    # =========================================================================
    # FRAMEWORK SUMMARY
    # =========================================================================
    
    def get_framework_summary(self) -> Dict[str, Any]:
        """
        Get a summary of all loaded framework components.
        Useful for documentation and thesis validation.
        """
        self.load_all()
        
        return {
            "subjects": {
                "count": len(self._subjects),
                "types": list(self._subjects.keys()),
                "total_capabilities": sum(
                    len(s.capabilities) for s in self._subjects.values()
                )
            },
            "trust_boundaries": {
                "count": len(self._boundaries),
                "phases": list(self._boundaries.keys()),
                "enforcement_modes": {
                    b.phase: b.enforcement_mode for b in self._boundaries.values()
                }
            },
            "threat_model": {
                "taxonomy_id": self._threat_model.taxonomy_id if self._threat_model else None,
                "categories": list(self._threat_model.threats.keys()) if self._threat_model else [],
                "total_threats": len(self._threat_model.get_all_threats()) if self._threat_model else 0,
                "total_mitigations": len(self._threat_model.mitigations) if self._threat_model else 0
            },
            "artifact_schema": {
                "schema_id": self._artifact_schema.schema_id if self._artifact_schema else None,
                "artifact_types": len(self._artifact_schema.artifact_types) if self._artifact_schema else 0,
                "hash_algorithm": self._artifact_schema.hash_algorithm if self._artifact_schema else None
            },
            "api_security": {
                "schema_id": self._api_schema.schema_id if self._api_schema else None,
                "tls_required": self._api_schema.tls_required if self._api_schema else None,
                "min_tls_version": self._api_schema.min_tls_version if self._api_schema else None
            }
        }
    
    # =========================================================================
    # VALIDATION HELPERS
    # =========================================================================
    
    def validate_subject_for_boundary(
        self,
        subject_type: str,
        trust_score: float,
        capabilities: List[str],
        boundary_phase: str
    ) -> Dict[str, Any]:
        """
        Validate if a subject meets requirements for a trust boundary.
        
        Returns:
            Dict with 'allowed', 'reason', and 'missing_requirements'
        """
        boundary = self.get_boundary(boundary_phase)
        if not boundary:
            return {
                "allowed": False,
                "reason": f"Unknown boundary phase: {boundary_phase}",
                "missing_requirements": []
            }
        
        # Check trust score
        min_score = boundary.get_minimum_trust_score(subject_type)
        if trust_score < min_score:
            return {
                "allowed": False,
                "reason": f"Trust score {trust_score:.2f} below minimum {min_score:.2f}",
                "missing_requirements": [f"trust_score >= {min_score}"]
            }
        
        # Check capabilities
        required_caps = boundary.get_required_capabilities(subject_type)
        missing_caps = [c for c in required_caps if c not in capabilities]
        
        if missing_caps:
            return {
                "allowed": False,
                "reason": f"Missing required capabilities: {missing_caps}",
                "missing_requirements": missing_caps
            }
        
        return {
            "allowed": True,
            "reason": "Subject meets all boundary requirements",
            "missing_requirements": []
        }
    
    def get_applicable_threats(self, boundary_phase: str) -> List[ThreatDefinition]:
        """Get threats applicable to a specific SDLC phase/boundary."""
        threat_model = self.get_threat_model()
        applicable = []
        
        # Map phases to affected components
        phase_components = {
            "requirements": ["Subject authentication", "API Gateway"],
            "design": ["Threat modeling", "Policy store"],
            "implementation": ["Code generation", "Artifact storage"],
            "verification": ["Verification boundary", "Attestation system"],
            "deployment": ["Deployment boundary", "Production access"]
        }
        
        components = phase_components.get(boundary_phase, [])
        
        for category, threats in threat_model.threats.items():
            for threat in threats:
                # Check if any affected component matches
                if any(comp in threat.affected_components for comp in components):
                    applicable.append(threat)
        
        return applicable


# =============================================================================
# GLOBAL INSTANCE
# =============================================================================

# Singleton framework loader
_framework_loader: Optional[FrameworkLoader] = None


def get_framework_loader() -> FrameworkLoader:
    """Get the global framework loader instance."""
    global _framework_loader
    if _framework_loader is None:
        _framework_loader = FrameworkLoader()
        _framework_loader.load_all()
    return _framework_loader


# =============================================================================
# CONVENIENCE FUNCTIONS
# =============================================================================

def get_subject_definition(subject_type: str, framework_root: Optional[Path] = None) -> Optional[SubjectDefinition]:
    """
    Get subject definition by type.
    
    Args:
        subject_type: The type of subject (e.g., 'developer', 'analyst')
        framework_root: Optional path to framework root. If not provided, uses default.
    """
    if framework_root:
        loader = FrameworkLoader(framework_root)
        loader.load_subjects()
        return loader.get_subject(subject_type)
    return get_framework_loader().get_subject(subject_type)


def get_trust_boundary(phase: str, framework_root: Optional[Path] = None) -> Optional[TrustBoundaryDefinition]:
    """
    Get trust boundary definition by phase.
    
    Args:
        phase: The SDLC phase (e.g., 'implementation', 'verification')
        framework_root: Optional path to framework root. If not provided, uses default.
    """
    if framework_root:
        loader = FrameworkLoader(framework_root)
        loader.load_trust_boundaries()
        return loader.get_boundary(phase)
    return get_framework_loader().get_boundary(phase)


def get_threat_model(framework_root: Optional[Path] = None) -> ThreatModel:
    """
    Get the complete threat model.
    
    Args:
        framework_root: Optional path to framework root. If not provided, uses default.
    """
    if framework_root:
        loader = FrameworkLoader(framework_root)
        loader.load_threat_model()
        return loader.get_threat_model()
    return get_framework_loader().get_threat_model()


def validate_subject_access(
    subject: SubjectDefinition,
    boundary: TrustBoundaryDefinition,
    required_capabilities: Optional[List[str]] = None
) -> Dict[str, Any]:
    """
    Validate subject access to a trust boundary.
    
    This is a higher-level validation that takes full Subject and Boundary objects
    rather than just their IDs.
    
    Args:
        subject: The subject definition to validate
        boundary: The trust boundary to check access for
        required_capabilities: Optional list of specific capabilities to check
    
    Returns:
        Dict with 'allowed', 'reason', and 'details'
    """
    details = {
        "subject_id": subject.subject_id,
        "subject_type": subject.subject_type,
        "boundary_id": boundary.boundary_id,
        "boundary_phase": boundary.phase,
        "checks": []
    }
    
    # Check trust score
    min_score = boundary.get_minimum_trust_score(subject.subject_type)
    subject_score = subject.initial_trust_score
    
    trust_check = {
        "check": "trust_score",
        "required": min_score,
        "actual": subject_score,
        "passed": subject_score >= min_score
    }
    details["checks"].append(trust_check)
    
    if not trust_check["passed"]:
        return {
            "allowed": False,
            "reason": f"Trust score {subject_score:.2f} below minimum {min_score:.2f}",
            "details": details
        }
    
    # Check capabilities
    if required_capabilities:
        caps_to_check = required_capabilities
    else:
        caps_to_check = boundary.get_required_capabilities(subject.subject_type)
    
    subject_caps = subject.get_capability_ids()
    missing = [c for c in caps_to_check if c not in subject_caps]
    
    cap_check = {
        "check": "capabilities",
        "required": caps_to_check,
        "actual": subject_caps,
        "missing": missing,
        "passed": len(missing) == 0
    }
    details["checks"].append(cap_check)
    
    if not cap_check["passed"]:
        return {
            "allowed": False,
            "reason": f"Missing required capabilities: {missing}",
            "details": details
        }
    
    return {
        "allowed": True,
        "reason": "Subject meets all boundary requirements",
        "details": details
    }
