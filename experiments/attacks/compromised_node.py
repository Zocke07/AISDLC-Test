"""
Compromised Node Attack Implementations.

Implements attack T-2 from the STRIDE threat model.
A compromised node behaves normally initially, then turns malicious mid-training.
"""

import torch
import numpy as np
from typing import Dict, Optional
import copy


class CompromisedNodeBehavior:
    """
    Simulates a node that gets compromised at a specific round.
    
    Maps to: T-2 (Compromised Edge Node)
    Detection: Gate 5 (Behavioral Consistency — sudden deviation),
               Trust Engine (trust score decay after compromise)
    """
    
    def __init__(
        self,
        compromise_round: int = 25,
        attack_type: str = "gradient_scaling",
        scale_factor: float = 10.0,
        noise_std: float = 1.0,
        seed: int = 42
    ):
        self.compromise_round = compromise_round
        self.attack_type = attack_type
        self.scale_factor = scale_factor
        self.noise_std = noise_std
        self.rng = np.random.RandomState(seed)
        self.is_compromised = False
        self.pre_compromise_updates = []  # Store normal behavior profile
    
    def check_compromise(self, current_round: int) -> bool:
        """Check if node should be compromised at this round."""
        if current_round >= self.compromise_round:
            self.is_compromised = True
        return self.is_compromised
    
    def store_normal_behavior(self, update: Dict[str, np.ndarray]):
        """Store a normal update for behavioral baseline."""
        self.pre_compromise_updates.append(
            {k: v.copy() for k, v in update.items()}
        )
    
    def apply_attack(
        self,
        model_update: Dict[str, np.ndarray],
        current_round: int
    ) -> Dict[str, np.ndarray]:
        """
        Apply attack if compromised, otherwise return normal update.
        """
        if not self.check_compromise(current_round):
            self.store_normal_behavior(model_update)
            return model_update
        
        if self.attack_type == "gradient_scaling":
            return self._gradient_scaling(model_update)
        elif self.attack_type == "noise_injection":
            return self._noise_injection(model_update)
        elif self.attack_type == "targeted_flip":
            return self._targeted_flip(model_update)
        elif self.attack_type == "stealthy_poisoning":
            return self._stealthy_poisoning(model_update)
        else:
            raise ValueError(f"Unknown attack type: {self.attack_type}")
    
    def _gradient_scaling(
        self, update: Dict[str, np.ndarray]
    ) -> Dict[str, np.ndarray]:
        """Scale gradients by a large factor."""
        return {k: v * self.scale_factor for k, v in update.items()}
    
    def _noise_injection(
        self, update: Dict[str, np.ndarray]
    ) -> Dict[str, np.ndarray]:
        """Replace gradients with Gaussian noise."""
        return {
            k: self.rng.randn(*v.shape).astype(v.dtype) * self.noise_std
            for k, v in update.items()
        }
    
    def _targeted_flip(
        self, update: Dict[str, np.ndarray]
    ) -> Dict[str, np.ndarray]:
        """Negate all gradients to maximize loss."""
        return {k: -v for k, v in update.items()}
    
    def _stealthy_poisoning(
        self, update: Dict[str, np.ndarray]
    ) -> Dict[str, np.ndarray]:
        """
        Add small perturbations that stay within statistical bounds.
        This tests whether Gate 4 and Gate 5 can detect subtle attacks.
        """
        poisoned = {}
        for key, param in update.items():
            # Add noise calibrated to be JUST under detection threshold
            # sigma_multiplier=3.0, so stay within ~2.5 sigma
            noise_scale = param.std() * 2.0
            noise = self.rng.randn(*param.shape).astype(param.dtype) * noise_scale
            poisoned[key] = param + noise
        return poisoned


class SybilAttack:
    """
    Sybil attack: single attacker registers multiple fake identities.
    
    Maps to: T-6 (Sybil Attack)
    Detection: PEP-1 (Node Registration — rate limiting + attestation),
               Trust Engine (correlated trust score patterns)
    """
    
    def __init__(
        self,
        num_sybil_identities: int = 3,
        base_node_id: str = "sybil-attacker",
        seed: int = 42
    ):
        self.num_sybil_identities = num_sybil_identities
        self.base_node_id = base_node_id
        self.rng = np.random.RandomState(seed)
        self.sybil_ids = [
            f"{base_node_id}-{i}" for i in range(num_sybil_identities)
        ]
    
    def generate_correlated_updates(
        self,
        base_update: Dict[str, torch.Tensor],
        correlation: float = 0.95
    ) -> list:
        """
        Generate correlated updates from multiple Sybil identities.
        High correlation is a detection signal.
        """
        sybil_updates = []
        for sid in self.sybil_ids:
            noise_scale = 1.0 - correlation
            noisy_update = {
                k: v + torch.randn_like(v) * v.std() * noise_scale
                for k, v in base_update.items()
            }
            sybil_updates.append({
                "node_id": sid,
                "update": noisy_update
            })
        return sybil_updates


class FreeRidingAttack:
    """
    Free-riding attack: node submits minimal/zero updates to benefit
    from global model without contributing.
    
    Maps to: T-7 (Free-Riding Node)
    Detection: Gate 4 (near-zero magnitude), Gate 5 (no learning signal)
    """
    
    def __init__(self, noise_scale: float = 0.001):
        self.noise_scale = noise_scale
    
    def generate_fake_update(
        self, model_template: Dict[str, torch.Tensor]
    ) -> Dict[str, torch.Tensor]:
        """Generate a near-zero update that mimics having done work."""
        return {
            k: torch.randn_like(v) * self.noise_scale
            for k, v in model_template.items()
        }
