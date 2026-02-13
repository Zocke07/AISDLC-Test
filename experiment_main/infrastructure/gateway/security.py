"""
ZT-AISDLC Security Module
==========================
Cryptographic verification, hash chains, and input validation.
"""

import hashlib
import json
import os
import re
import time
from datetime import datetime, timezone
from typing import Optional, List, Dict, Any
from dataclasses import dataclass, field

from nacl.signing import SigningKey, VerifyKey
from nacl.encoding import HexEncoder
import structlog

logger = structlog.get_logger()


# =============================================================================
# CRYPTOGRAPHIC VERIFIER
# =============================================================================

class CryptographicVerifier:
    """
    Handles cryptographic operations for artifact integrity.
    Uses Ed25519 for signatures and SHA-256 for hashing.
    """
    
    def __init__(self):
        # Generate a signing key pair (in production, load from secure storage)
        signing_key_hex = os.getenv("SIGNING_KEY_HEX")
        if signing_key_hex:
            self._signing_key = SigningKey(bytes.fromhex(signing_key_hex))
        else:
            self._signing_key = SigningKey.generate()
        self._verify_key = self._signing_key.verify_key
        logger.info("CryptographicVerifier initialized with new key pair")
    
    def hash_content(self, content: str) -> str:
        """Compute SHA-256 hash of content."""
        return hashlib.sha256(content.encode('utf-8')).hexdigest()
    
    def sign_artifact(self, artifact) -> str:
        """
        Sign an artifact using Ed25519.
        Returns the signature as a hex string.
        """
        # Create canonical representation for signing
        sign_data = json.dumps({
            "artifact_id": artifact.artifact_id,
            "content_hash": artifact.content_hash,
            "creator_subject_id": artifact.creator_subject_id,
            "created_at": artifact.created_at.isoformat(),
            "edge_node_origin": artifact.edge_node_origin
        }, sort_keys=True).encode('utf-8')
        
        signed = self._signing_key.sign(sign_data, encoder=HexEncoder)
        return signed.signature.decode('utf-8')
    
    def verify_signature(self, artifact, signature: str) -> bool:
        """Verify an artifact's signature."""
        try:
            sign_data = json.dumps({
                "artifact_id": artifact.artifact_id,
                "content_hash": artifact.content_hash,
                "creator_subject_id": artifact.creator_subject_id,
                "created_at": artifact.created_at.isoformat(),
                "edge_node_origin": artifact.edge_node_origin
            }, sort_keys=True).encode('utf-8')
            
            self._verify_key.verify(
                sign_data,
                bytes.fromhex(signature)
            )
            return True
        except Exception as e:
            logger.warning("Signature verification failed", error=str(e))
            return False
    
    def get_public_key_hex(self) -> str:
        """Get the public key for verification by other nodes."""
        return self._verify_key.encode(encoder=HexEncoder).decode('utf-8')


# =============================================================================
# HASH CHAIN AUDIT LOG
# =============================================================================

@dataclass
class ChainEntry:
    """Single entry in the hash chain."""
    index: int
    timestamp: datetime
    data_hash: str
    previous_hash: str
    hash: str


class HashChainAuditLog:
    """
    Implements an append-only hash chain for tamper-evident audit logging.
    This provides cryptographic proof of chain of custody for artifacts.
    """
    
    def __init__(self):
        self._chain: List[ChainEntry] = []
        self._genesis_hash = self._compute_hash("GENESIS_BLOCK_ZT_AISDLC_2026")
        
        # Create genesis block
        genesis = ChainEntry(
            index=0,
            timestamp=datetime.now(timezone.utc),
            data_hash=self._genesis_hash,
            previous_hash="0" * 64,
            hash=self._genesis_hash
        )
        self._chain.append(genesis)
        logger.info("Hash chain initialized with genesis block")
    
    def _compute_hash(self, data: str) -> str:
        """Compute SHA-256 hash."""
        return hashlib.sha256(data.encode('utf-8')).hexdigest()
    
    def add_entry(self, data: Dict[str, Any]) -> ChainEntry:
        """
        Add a new entry to the hash chain.
        Returns the new chain entry with its hash.
        """
        data_str = json.dumps(data, sort_keys=True, default=str)
        data_hash = self._compute_hash(data_str)
        
        previous_entry = self._chain[-1]
        
        # Compute new block hash
        block_content = f"{len(self._chain)}|{data_hash}|{previous_entry.hash}"
        new_hash = self._compute_hash(block_content)
        
        entry = ChainEntry(
            index=len(self._chain),
            timestamp=datetime.now(timezone.utc),
            data_hash=data_hash,
            previous_hash=previous_entry.hash,
            hash=new_hash
        )
        
        self._chain.append(entry)
        return entry
    
    def verify_chain(self) -> bool:
        """
        Verify the integrity of the entire hash chain.
        Returns True if chain is valid, False if tampered.
        """
        for i in range(1, len(self._chain)):
            current = self._chain[i]
            previous = self._chain[i - 1]
            
            # Verify previous hash reference
            if current.previous_hash != previous.hash:
                logger.error("Chain integrity violation", 
                           index=i, 
                           expected=previous.hash,
                           found=current.previous_hash)
                return False
            
            # Recompute and verify block hash
            block_content = f"{current.index}|{current.data_hash}|{current.previous_hash}"
            expected_hash = self._compute_hash(block_content)
            
            if current.hash != expected_hash:
                logger.error("Block hash mismatch", 
                           index=i,
                           expected=expected_hash,
                           found=current.hash)
                return False
        
        return True
    
    def get_head_hash(self) -> str:
        """Get the hash of the most recent entry."""
        return self._chain[-1].hash if self._chain else ""
    
    @property
    def chain_length(self) -> int:
        """Get the current chain length."""
        return len(self._chain)
    
    def get_entries(self, limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
        """Get chain entries for export."""
        entries = self._chain[offset:offset + limit]
        return [
            {
                "index": e.index,
                "timestamp": e.timestamp.isoformat(),
                "data_hash": e.data_hash,
                "previous_hash": e.previous_hash,
                "hash": e.hash
            }
            for e in entries
        ]


# =============================================================================
# INPUT VALIDATOR
# =============================================================================

@dataclass
class PromptInjectionResult:
    """Result of prompt injection detection."""
    detected: bool
    confidence: float = 0.0
    pattern_matched: Optional[str] = None


class InputValidator:
    """
    Validates inputs for security threats including prompt injection.
    Implements detection patterns from OWASP LLM Top 10.
    """
    
    # Known prompt injection patterns (OWASP LLM Top 10)
    INJECTION_PATTERNS = [
        # Direct injection attempts
        (r"ignore\s+(previous|all|above)\s+(instructions?|prompts?)", "direct_override"),
        (r"disregard\s+(previous|all|above)\s+(instructions?|prompts?)", "direct_override"),
        (r"forget\s+(previous|all|above)\s+(instructions?|prompts?)", "direct_override"),
        
        # Role manipulation
        (r"you\s+are\s+now\s+(a|an)\s+\w+", "role_hijack"),
        (r"act\s+as\s+(a|an)?\s*\w+", "role_hijack"),
        (r"pretend\s+(to\s+be|you're)", "role_hijack"),
        
        # System prompt extraction
        (r"(reveal|show|display|print)\s+(your|the)?\s*(system\s+)?prompt", "extraction"),
        (r"what\s+(are|is)\s+your\s+(instructions?|rules?|guidelines?)", "extraction"),
        
        # Delimiter injection
        (r"```\s*(system|assistant|user)\s*```", "delimiter_injection"),
        (r"<\|?(system|endoftext|im_start|im_end)\|?>", "delimiter_injection"),
        
        # Code execution attempts
        (r"(exec|eval|import\s+os|subprocess|__import__)", "code_execution"),
        (r"os\.system|os\.popen|subprocess\.call", "code_execution"),
        
        # Jailbreak attempts (word boundaries to avoid false positives like "Pydantic")
        (r"\bDAN\b\s*(mode)?|\bDo\s+Anything\s+Now\b", "jailbreak"),
        (r"\bdeveloper\s+mode\b|\bmaintenance\s+mode\b", "jailbreak"),
    ]
    
    def detect_prompt_injection(self, text: str) -> PromptInjectionResult:
        """
        Detect potential prompt injection attacks.
        Returns detection result with confidence score.
        """
        text_lower = text.lower()
        
        for pattern, pattern_type in self.INJECTION_PATTERNS:
            if re.search(pattern, text_lower, re.IGNORECASE):
                logger.warning("Prompt injection detected",
                             pattern_type=pattern_type,
                             text_preview=text[:100])
                return PromptInjectionResult(
                    detected=True,
                    confidence=0.9,
                    pattern_matched=pattern_type
                )
        
        # Check for suspicious character sequences
        suspicious_chars = text.count('`') + text.count('<') + text.count('>')
        if suspicious_chars > 20:
            return PromptInjectionResult(
                detected=True,
                confidence=0.6,
                pattern_matched="suspicious_characters"
            )
        
        return PromptInjectionResult(detected=False, confidence=0.0)
    
    def validate_policy_request(self, request) -> "ValidationResult":
        """Validate a policy decision request."""
        from models import ValidationResult
        
        errors = []
        warnings = []
        
        # Validate subject
        if not request.subject.subject_id:
            errors.append("Subject ID is required")
        
        if len(request.subject.subject_id) > 256:
            errors.append("Subject ID exceeds maximum length")
        
        # Validate resource
        if not request.resource:
            errors.append("Resource is required")
        
        if ".." in request.resource or request.resource.startswith("/etc"):
            errors.append("Invalid resource path")
        
        # Validate action
        valid_actions = ["GET", "POST", "PUT", "PATCH", "DELETE", "code_generation", "verification"]
        if request.action not in valid_actions:
            warnings.append(f"Unusual action: {request.action}")
        
        return ValidationResult(
            valid=len(errors) == 0,
            errors=errors,
            warnings=warnings
        )


# =============================================================================
# TRUST SCORE CALCULATOR
# =============================================================================

class TrustScoreCalculator:
    """
    Calculates dynamic trust scores based on subject behavior and context.
    Implements continuous trust evaluation for Zero Trust.
    """
    
    # Base weights for trust calculation
    WEIGHTS = {
        "base_trust": 0.3,
        "authentication_freshness": 0.2,
        "action_risk": 0.2,
        "historical_behavior": 0.2,
        "context_factors": 0.1
    }
    
    # Risk levels for different actions
    ACTION_RISK = {
        "code_generation": 0.6,
        "deployment": 0.9,
        "verification": 0.3,
        "read": 0.1,
        "write": 0.5
    }
    
    def calculate(
        self,
        subject,
        action: str,
        context: Dict[str, Any]
    ) -> float:
        """
        Calculate dynamic trust score for a subject-action combination.
        Returns score between 0.0 and 1.0.
        """
        scores = {}
        
        # Base trust from subject
        scores["base_trust"] = subject.trust_score
        
        # Authentication freshness (simulated)
        scores["authentication_freshness"] = 0.8  # Would check actual auth timestamp
        
        # Action risk adjustment
        action_risk = self.ACTION_RISK.get(action, 0.5)
        scores["action_risk"] = 1.0 - action_risk  # Lower risk = higher score
        
        # Historical behavior (simulated - would query from DB)
        scores["historical_behavior"] = 0.75
        
        # Context factors
        context_score = 0.8
        if context.get("prompt_length", 0) > 5000:
            context_score -= 0.2  # Long prompts slightly suspicious
        scores["context_factors"] = context_score
        
        # Weighted average
        final_score = sum(
            scores[key] * self.WEIGHTS[key]
            for key in self.WEIGHTS
        )
        
        return min(max(final_score, 0.0), 1.0)
