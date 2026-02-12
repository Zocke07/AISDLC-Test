"""
ZT-AI-SDLC Node Identity Management

Manages the edge node's certificate, public/private key, and heartbeat.
"""

import hashlib
import os
import logging
from typing import Optional, Dict
from datetime import datetime

logger = logging.getLogger("zt-ai-sdlc.node_identity")


class NodeIdentity:
    """
    Manages cryptographic identity for an edge node.
    
    Handles:
    - Key generation
    - Registration with CA
    - Round-bound heartbeat generation
    - Certificate status tracking
    """

    def __init__(self, node_id: str):
        self.node_id = node_id
        self.private_key = os.urandom(32)
        self.public_key = hashlib.sha256(self.private_key).hexdigest()
        self.certificate = None
        self.is_registered = False

    def get_attestation(self, container_id: str, image_hash: str) -> dict:
        """Generate attestation data for registration."""
        return {
            "container_id": container_id,
            "image_hash": image_hash,
            "resource_declaration": {
                "cpu_cores": 2,
                "memory_mb": 2048,
                "gpu_available": False,
            },
            "node_id": self.node_id,
            "public_key": self.public_key,
            "timestamp": datetime.utcnow().isoformat(),
        }

    def generate_heartbeat(self, round_number: int) -> dict:
        """Generate signed heartbeat for round re-authentication."""
        nonce = hashlib.sha256(
            f"{self.node_id}:{round_number}:{self.private_key.hex()}".encode()
        ).hexdigest()

        return {
            "node_id": self.node_id,
            "round_number": round_number,
            "nonce": nonce,
            "timestamp": datetime.utcnow().isoformat(),
        }

    def sign_update(self, content_hash: str) -> str:
        """Sign a model update (content hash) with private key."""
        import hmac
        signature = hmac.new(
            self.private_key,
            content_hash.encode(),
            hashlib.sha256,
        ).hexdigest()
        return signature
