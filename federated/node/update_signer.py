"""
ZT-AI-SDLC Update Signer

Signs model updates (gradients) before submission to aggregation server.
"""

import hashlib
import numpy as np
import logging
from typing import Dict

logger = logging.getLogger("zt-ai-sdlc.update_signer")


class UpdateSigner:
    """Signs and packages model updates with authentication metadata."""

    @staticmethod
    def sign_update(
        update: Dict[str, np.ndarray],
        node_id: str,
        round_number: int,
        private_key: bytes,
    ) -> dict:
        """
        Sign a model update for submission.
        
        Returns a package containing:
        - Serialized update
        - Content hash
        - Signature
        - Round nonce
        - Node ID
        """
        # Serialize update to bytes
        flat = np.concatenate([v.flatten() for v in update.values()])
        content_bytes = flat.tobytes()
        content_hash = hashlib.sha256(content_bytes).hexdigest()

        # Create round nonce
        import hmac
        round_nonce = hmac.new(
            private_key,
            f"{node_id}:{round_number}".encode(),
            hashlib.sha256,
        ).hexdigest()

        # Sign content hash
        signature = hmac.new(
            private_key,
            content_hash.encode(),
            hashlib.sha256,
        ).hexdigest()

        return {
            "node_id": node_id,
            "round_number": round_number,
            "round_nonce": round_nonce,
            "content_hash": content_hash,
            "signature": signature,
            "update": update,
            "flat_update": flat,
        }

    @staticmethod
    def verify_update_signature(
        package: dict,
        public_key_hash: str,
        private_key: bytes,
    ) -> bool:
        """Verify update package signature."""
        import hmac as hmac_mod
        expected_sig = hmac_mod.new(
            private_key,
            package["content_hash"].encode(),
            hashlib.sha256,
        ).hexdigest()
        return hmac_mod.compare_digest(package["signature"], expected_sig)
