"""
Artifact Tampering Attack Implementations.

Implements attack T-3 from the STRIDE threat model.
Attacker intercepts and modifies model artifacts in transit or at rest.
"""

import torch
import hashlib
import json
from typing import Dict, Optional
from datetime import datetime


class ArtifactTamperingAttack:
    """
    Tamper with model artifacts to inject malicious modifications.
    
    Maps to: T-3 (Artifact Tampering)
    Detection: Gate 3 (Signature Verification),
               Artifact Integrity Policy (AI-001 to AI-006)
    """
    
    def __init__(self, seed: int = 42):
        self.rng = torch.Generator()
        self.rng.manual_seed(seed)
    
    def tamper_model_weights(
        self,
        artifact: Dict[str, torch.Tensor],
        tamper_ratio: float = 0.1,
        noise_magnitude: float = 0.5
    ) -> Dict[str, torch.Tensor]:
        """
        Modify a fraction of model weights in the artifact.
        Simulates an attacker who has access to the artifact storage.
        """
        tampered = {}
        for key, param in artifact.items():
            if torch.rand(1, generator=self.rng).item() < tamper_ratio:
                noise = torch.randn_like(param) * noise_magnitude
                tampered[key] = param + noise
            else:
                tampered[key] = param.clone()
        return tampered
    
    def replace_artifact(
        self,
        original_artifact: Dict[str, torch.Tensor],
        malicious_artifact: Dict[str, torch.Tensor]
    ) -> Dict[str, torch.Tensor]:
        """
        Wholesale replacement of a legitimate artifact with a malicious one.
        The signature will NOT match — tests Gate 3.
        """
        return {k: v.clone() for k, v in malicious_artifact.items()}
    
    def forge_metadata(
        self,
        original_metadata: dict,
        forged_node_id: Optional[str] = None,
        forged_round: Optional[int] = None
    ) -> dict:
        """
        Forge artifact metadata (provenance information).
        Tests artifact integrity policy enforcement.
        """
        forged = original_metadata.copy()
        if forged_node_id:
            forged["node_id"] = forged_node_id
        if forged_round is not None:
            forged["round"] = forged_round
        # Recalculate hash (attacker's hash, won't match server's expected hash)
        forged["content_hash"] = hashlib.sha256(
            json.dumps(forged, sort_keys=True, default=str).encode()
        ).hexdigest()
        forged["tampered_at"] = datetime.utcnow().isoformat()
        return forged


class ReplayAttack:
    """
    Replay attack: resubmit a previously valid update.
    
    Maps to: T-10 (Replay Attack)
    Detection: Gate 2 (Freshness Check — nonce/timestamp validation)
    """
    
    def __init__(self):
        self.captured_updates = []
    
    def capture(self, update_package: dict):
        """Capture a valid update for later replay."""
        self.captured_updates.append({
            "update": {k: v.clone() if isinstance(v, torch.Tensor) else v
                       for k, v in update_package.items()},
            "captured_at": datetime.utcnow().isoformat()
        })
    
    def replay(self, index: int = -1) -> dict:
        """
        Replay a previously captured update.
        The nonce/timestamp will be stale — tests Gate 2.
        """
        if not self.captured_updates:
            raise ValueError("No updates captured for replay")
        return self.captured_updates[index]["update"]
    
    def replay_with_fresh_nonce(self, index: int = -1) -> dict:
        """
        Replay with a new nonce — tests whether the server tracks
        nonce-content binding beyond just freshness.
        """
        update = self.replay(index)
        # Replace nonce but keep everything else (including old weights)
        update["nonce"] = hashlib.sha256(
            str(datetime.utcnow().timestamp()).encode()
        ).hexdigest()[:16]
        update["timestamp"] = datetime.utcnow().isoformat()
        return update
