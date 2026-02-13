"""
ZT-AI-SDLC Artifact Signer

Ed25519 signing and verification for all artifacts
(model weights, gradients, configurations, reports).
"""

import hashlib
import json
import logging
from datetime import datetime
from typing import Optional, Tuple
from dataclasses import dataclass

from nacl.signing import SigningKey, VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError

logger = logging.getLogger("zt-ai-sdlc.signer")


@dataclass
class ArtifactMetadata:
    """Provenance metadata for a signed artifact."""
    artifact_id: str
    content_hash: str          # SHA-256 of content
    signature: str             # Hex-encoded Ed25519 signature
    creator_id: str
    creation_timestamp: str
    input_artifact_hashes: list
    artifact_type: str         # "model", "gradient", "config", "report"
    trust_score_at_creation: float


class ArtifactSigner:
    """
    Ed25519-based artifact signing and verification.

    Every artifact carries:
    1. SHA-256 content hash
    2. Ed25519 creator signature (detached, over the content hash)
    3. Provenance metadata
    """

    def __init__(self):
        self._signing_keys: dict[str, SigningKey] = {}
        self._verify_keys: dict[str, VerifyKey] = {}
        self._artifact_counter = 0

    def register_entity(self, entity_id: str, signing_key: SigningKey):
        """Register an entity's Ed25519 keypair for signing."""
        self._signing_keys[entity_id] = signing_key
        self._verify_keys[entity_id] = signing_key.verify_key

    def register_verify_key(self, entity_id: str, verify_key: VerifyKey):
        """Register only the public key (for verification-only peers)."""
        self._verify_keys[entity_id] = verify_key

    def sign_artifact(
        self,
        content: bytes,
        creator_id: str,
        artifact_type: str,
        input_hashes: list = None,
        trust_score: float = 1.0,
    ) -> Optional[ArtifactMetadata]:
        """Sign artifact content and produce provenance metadata."""
        sk = self._signing_keys.get(creator_id)
        if sk is None:
            logger.error(f"No signing key registered for {creator_id}")
            return None

        content_hash = hashlib.sha256(content).hexdigest()

        # Ed25519 detached signature over the content hash
        sig_bytes = sk.sign(content_hash.encode()).signature
        signature_hex = sig_bytes.hex()

        self._artifact_counter += 1
        metadata = ArtifactMetadata(
            artifact_id=f"ART-{self._artifact_counter:06d}",
            content_hash=content_hash,
            signature=signature_hex,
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
        Verify artifact integrity (hash) and authenticity (Ed25519 sig).
        """
        # 1. Content hash
        actual_hash = hashlib.sha256(content).hexdigest()
        if actual_hash != metadata.content_hash:
            return False, (
                f"Content hash mismatch: expected {metadata.content_hash}, "
                f"got {actual_hash}"
            )

        # 2. Ed25519 signature
        vk = self._verify_keys.get(metadata.creator_id)
        if vk is None:
            return False, f"Unknown creator: {metadata.creator_id}"

        try:
            sig_bytes = bytes.fromhex(metadata.signature)
            vk.verify(metadata.content_hash.encode(), sig_bytes)
        except (BadSignatureError, ValueError):
            return False, "Ed25519 signature verification failed"

        return True, "Artifact verified: hash and Ed25519 signature valid"
