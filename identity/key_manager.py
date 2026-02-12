"""
ZT-AI-SDLC Key Manager

Manages key generation, storage, and rotation for all entities.
Simplified for experimental purposes — production would use HSM/Vault.
"""

import os
import hashlib
import json
import logging
from pathlib import Path
from typing import Dict, Optional

logger = logging.getLogger("zt-ai-sdlc.keys")


class KeyManager:
    """
    Key management for ZT-AI-SDLC entities.
    
    Generates and stores cryptographic keys for nodes, agents, and the CA.
    Uses OS random for key generation (cryptographically secure).
    """

    def __init__(self, key_store_path: str = "results/key_store"):
        self.key_store_path = Path(key_store_path)
        self.key_store_path.mkdir(parents=True, exist_ok=True)
        self.keys: Dict[str, bytes] = {}

    def generate_key(self, entity_id: str, key_size: int = 32) -> bytes:
        """Generate a new cryptographic key for an entity."""
        key = os.urandom(key_size)
        self.keys[entity_id] = key
        logger.info(f"Generated key for {entity_id}")
        return key

    def get_key(self, entity_id: str) -> Optional[bytes]:
        """Retrieve key for an entity."""
        return self.keys.get(entity_id)

    def rotate_key(self, entity_id: str) -> bytes:
        """Rotate key for an entity (generate new, discard old)."""
        old_key = self.keys.get(entity_id)
        new_key = self.generate_key(entity_id)
        logger.info(f"Rotated key for {entity_id}")
        return new_key

    def save_keys(self):
        """Save key metadata to disk (not the actual keys in production)."""
        metadata = {
            eid: hashlib.sha256(key).hexdigest()
            for eid, key in self.keys.items()
        }
        with open(self.key_store_path / "key_metadata.json", "w") as f:
            json.dump(metadata, f, indent=2)

    def clear(self):
        """Clear all keys (for new experiment run)."""
        self.keys.clear()
        for f in self.key_store_path.glob("*"):
            f.unlink()
