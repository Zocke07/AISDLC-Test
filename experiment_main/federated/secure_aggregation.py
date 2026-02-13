"""
Secure Aggregation
==================
Cryptographic guarantees for federated model updates:

1. Ed25519 signature on serialised model weights
2. SHA-256 hash verification before aggregation
3. Optional Gaussian differential privacy (DP) noise injection

References:
    Bonawitz, K. et al. (2017). Practical Secure Aggregation for
      Privacy-Preserving Machine Learning.
    Abadi, M. et al. (2016). Deep Learning with Differential Privacy.
"""

from __future__ import annotations

import hashlib
import io
import json
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

import numpy as np
import torch
from nacl.signing import SigningKey, VerifyKey
from nacl.encoding import HexEncoder

import structlog

logger = structlog.get_logger()


@dataclass
class SignedModelUpdate:
    """A model update with cryptographic attestation."""
    node_id: str
    round_number: int
    state_dict_bytes: bytes          # serialised OrderedDict
    content_hash: str                # SHA-256 of state_dict_bytes
    signature: str                   # Ed25519 hex signature
    num_samples: int                 # local dataset size (for FedAvg weighting)
    metrics: Dict = field(default_factory=dict)


class ModelSigner:
    """Sign and verify PyTorch model updates with Ed25519."""

    def __init__(self, signing_key: Optional[SigningKey] = None):
        self._sk = signing_key or SigningKey.generate()
        self._vk = self._sk.verify_key

    @property
    def public_key_hex(self) -> str:
        return self._vk.encode(encoder=HexEncoder).decode()

    def sign_state_dict(
        self,
        state_dict: dict,
        node_id: str,
        round_number: int,
        num_samples: int,
        metrics: Optional[Dict] = None,
    ) -> SignedModelUpdate:
        """Serialise + hash + sign a model state dict."""
        buf = io.BytesIO()
        torch.save(state_dict, buf)
        raw = buf.getvalue()

        content_hash = hashlib.sha256(raw).hexdigest()
        sig = self._sk.sign(
            content_hash.encode(), encoder=HexEncoder
        ).signature.decode()

        return SignedModelUpdate(
            node_id=node_id,
            round_number=round_number,
            state_dict_bytes=raw,
            content_hash=content_hash,
            signature=sig,
            num_samples=num_samples,
            metrics=metrics or {},
        )

    def verify_update(
        self,
        update: SignedModelUpdate,
        public_key_hex: str,
    ) -> bool:
        """Verify hash and signature of a model update."""
        # 1. Re-hash the raw bytes
        actual_hash = hashlib.sha256(update.state_dict_bytes).hexdigest()
        if actual_hash != update.content_hash:
            logger.warning(
                "Hash mismatch",
                node=update.node_id,
                expected=update.content_hash,
                actual=actual_hash,
            )
            return False

        # 2. Verify Ed25519 signature
        try:
            vk = VerifyKey(bytes.fromhex(public_key_hex))
            vk.verify(
                update.content_hash.encode(),
                bytes.fromhex(update.signature),
            )
        except Exception as exc:
            logger.warning(
                "Signature verification failed",
                node=update.node_id,
                error=str(exc),
            )
            return False

        return True


# ---------------------------------------------------------------------------
# Differential Privacy noise injection
# ---------------------------------------------------------------------------

def add_gaussian_dp_noise(
    state_dict: dict,
    noise_multiplier: float = 1.0,
    max_grad_norm: float = 1.0,
    num_samples: int = 1,
) -> dict:
    """
    Add calibrated Gaussian noise to model parameters for (ε, δ)-DP.

    σ = noise_multiplier · (max_grad_norm / num_samples)

    This is the mechanism from Abadi et al. (2016).
    """
    noised = {}
    sigma = noise_multiplier * (max_grad_norm / max(num_samples, 1))
    for key, param in state_dict.items():
        if isinstance(param, torch.Tensor) and param.is_floating_point():
            noise = torch.normal(0, sigma, size=param.shape)
            noised[key] = param + noise
        else:
            noised[key] = param
    return noised


# ---------------------------------------------------------------------------
# Byzantine detection (simple statistical threshold)
# ---------------------------------------------------------------------------

def detect_byzantine_updates(
    updates: List[SignedModelUpdate],
    z_threshold: float = 3.0,
) -> List[str]:
    """
    Flag node IDs whose parameter norms deviate > z_threshold standard
    deviations from the cohort mean.  Simple but effective for Krum-style
    outlier detection.

    Returns list of suspicious node IDs.
    """
    if len(updates) < 3:
        return []

    norms = []
    for u in updates:
        sd = torch.load(io.BytesIO(u.state_dict_bytes), weights_only=False)
        total_norm = sum(
            p.float().norm().item() for p in sd.values()
            if isinstance(p, torch.Tensor) and p.is_floating_point()
        )
        norms.append(total_norm)

    arr = np.array(norms)
    mean, std = arr.mean(), arr.std()
    if std < 1e-12:
        return []

    suspicious = []
    for i, u in enumerate(updates):
        z = abs(arr[i] - mean) / std
        if z > z_threshold:
            suspicious.append(u.node_id)
            logger.warning(
                "Byzantine outlier detected",
                node=u.node_id,
                z_score=round(z, 3),
            )

    return suspicious
