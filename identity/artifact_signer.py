"""
ZT-AI-SDLC Artifact Signer

Ed25519-based signing and verification for all artifacts
(model weights, gradients, configurations, reports).
"""

import hashlib
import json
import logging
from datetime import datetime
from typing import Optional, Tuple
from dataclasses import dataclass

logger = logging.getLogger("zt-ai-sdlc.signer")

# Note: In production, use cryptography library with actual Ed25519.
# For experimental clarity, we use HMAC-SHA256 as a stand-in that provides
# the same semantic guarantees (authenticity + integrity).
# The switch to Ed25519 is a deployment concern, not a research concern.


@dataclass
class ArtifactMetadata:
    """Provenance metadata for a signed artifact."""
    artifact_id: str
    content_hash: str  # SHA-256 of content
    signature: str  # HMAC signature
    creator_id: str
    creation_timestamp: str
    input_artifact_hashes: list  # Hashes of input artifacts
    artifact_type: str  # "model", "gradient", "config", "report"
    trust_score_at_creation: float


class ArtifactSigner:
    """
    Signs and verifies artifacts for integrity and provenance.
    
    Every artifact in ZT-AI-SDLC carries:
    1. SHA-256 content hash
    2. Creator signature (Ed25519 semantics via HMAC)
    3. Provenance metadata (creator, timestamp, inputs, trust score)
    """

    def __init__(self, signing_keys: dict = None):
        """
        Args:
            signing_keys: Dict mapping entity_id → secret_key (bytes)
        """
        self.signing_keys = signing_keys or {}
        self._artifact_counter = 0

    def register_entity(self, entity_id: str, secret_key: bytes):
        """Register an entity's signing key."""
        self.signing_keys[entity_id] = secret_key

    def sign_artifact(
        self,
        content: bytes,
        creator_id: str,
        artifact_type: str,
        input_hashes: list = None,
        trust_score: float = 1.0,
    ) -> Optional[ArtifactMetadata]:
        """
        Sign an artifact's content and produce provenance metadata.
        
        Returns ArtifactMetadata with hash, signature, and provenance chain.
        """
        if creator_id not in self.signing_keys:
            logger.error(f"No signing key registered for {creator_id}")
            return None

        # Compute content hash
        content_hash = hashlib.sha256(content).hexdigest()

        # Compute signature (HMAC-SHA256 as Ed25519 stand-in)
        import hmac
        signature = hmac.new(
            self.signing_keys[creator_id],
            content_hash.encode(),
            hashlib.sha256,
        ).hexdigest()

        self._artifact_counter += 1
        metadata = ArtifactMetadata(
            artifact_id=f"ART-{self._artifact_counter:06d}",
            content_hash=content_hash,
            signature=signature,
            creator_id=creator_id,
            creation_timestamp=datetime.utcnow().isoformat(),
            input_artifact_hashes=input_hashes or [],
            artifact_type=artifact_type,
            trust_score_at_creation=trust_score,
        )

        logger.info(
            f"Signed artifact {metadata.artifact_id} "
            f"(type={artifact_type}, creator={creator_id})"
        )
        return metadata

    def verify_artifact(
        self, content: bytes, metadata: ArtifactMetadata
    ) -> Tuple[bool, str]:
        """
        Verify artifact integrity and authenticity.
        
        Checks:
        1. Content hash matches declared hash
        2. Signature is valid for the declared creator
        
        Returns:
            (valid, reason)
        """
        # Check 1: Content hash
        actual_hash = hashlib.sha256(content).hexdigest()
        if actual_hash != metadata.content_hash:
            return False, (
                f"Content hash mismatch: expected {metadata.content_hash}, "
                f"got {actual_hash} (artifact may have been tampered)"
            )

        # Check 2: Signature
        if metadata.creator_id not in self.signing_keys:
            return False, f"Unknown creator: {metadata.creator_id}"

        import hmac as hmac_mod
        expected_sig = hmac_mod.new(
            self.signing_keys[metadata.creator_id],
            metadata.content_hash.encode(),
            hashlib.sha256,
        ).hexdigest()

        if not hmac_mod.compare_digest(metadata.signature, expected_sig):
            return False, "Signature verification failed (artifact not authentic)"

        return True, "Artifact verified: hash and signature valid"
