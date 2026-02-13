"""
ZT-AI-SDLC Key Manager

Ed25519 key generation, storage, and rotation for all entities.
Uses PyNaCl (libsodium) for real cryptographic operations.
"""

import json
import logging
from pathlib import Path
from typing import Dict, Optional, Tuple

from nacl.signing import SigningKey, VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError

logger = logging.getLogger("zt-ai-sdlc.keys")


class KeyManager:
    """
    Ed25519 key management for ZT-AI-SDLC entities.

    Generates, stores, and rotates Ed25519 signing keypairs for
    nodes, agents, and the CA.
    """

    def __init__(self, key_store_path: str = "results/key_store"):
        self.key_store_path = Path(key_store_path)
        self.key_store_path.mkdir(parents=True, exist_ok=True)
        self._signing_keys: Dict[str, SigningKey] = {}
        self._verify_keys: Dict[str, VerifyKey] = {}

    # ── Key lifecycle ──────────────────────────────────────────

    def generate_keypair(self, entity_id: str) -> Tuple[SigningKey, VerifyKey]:
        """Generate a new Ed25519 signing / verify keypair."""
        sk = SigningKey.generate()
        vk = sk.verify_key
        self._signing_keys[entity_id] = sk
        self._verify_keys[entity_id] = vk
        logger.info(f"Generated Ed25519 keypair for {entity_id}")
        return sk, vk

    def get_signing_key(self, entity_id: str) -> Optional[SigningKey]:
        return self._signing_keys.get(entity_id)

    def get_verify_key(self, entity_id: str) -> Optional[VerifyKey]:
        return self._verify_keys.get(entity_id)

    def register_verify_key(self, entity_id: str, vk: VerifyKey):
        """Register an externally-provided verify key."""
        self._verify_keys[entity_id] = vk

    def rotate_keypair(self, entity_id: str) -> Tuple[SigningKey, VerifyKey]:
        """Rotate keypair — generate new, discard old."""
        pair = self.generate_keypair(entity_id)
        logger.info(f"Rotated Ed25519 keypair for {entity_id}")
        return pair

    # ── Signing / verification ─────────────────────────────────

    def sign(self, entity_id: str, message: bytes) -> bytes:
        """Return 64-byte detached Ed25519 signature."""
        sk = self._signing_keys.get(entity_id)
        if sk is None:
            raise ValueError(f"No signing key for {entity_id}")
        return sk.sign(message).signature

    def verify(self, entity_id: str, message: bytes, signature: bytes) -> bool:
        """Verify an Ed25519 signature."""
        vk = self._verify_keys.get(entity_id)
        if vk is None:
            return False
        try:
            vk.verify(message, signature)
            return True
        except BadSignatureError:
            return False

    # ── Persistence ────────────────────────────────────────────

    def save_keys(self):
        """Persist public-key hex.  Private keys stay in-memory only."""
        metadata: Dict[str, str] = {}
        for eid, vk in self._verify_keys.items():
            metadata[eid] = vk.encode(encoder=HexEncoder).decode()
        with open(self.key_store_path / "key_metadata.json", "w") as f:
            json.dump(metadata, f, indent=2)

    def clear(self):
        """Wipe all keys (for new experiment run)."""
        self._signing_keys.clear()
        self._verify_keys.clear()
        for fp in self.key_store_path.glob("*"):
            fp.unlink()
