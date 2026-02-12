"""
Model Poisoning Attack Implementations.

Implements attack T-1 from the STRIDE threat model.
These attacks are used ONLY for experimental evaluation of ZT-AI-SDLC defenses.
"""

import torch
import numpy as np
from typing import Dict, Optional


class LabelFlipAttack:
    """
    Label flipping attack: malicious node flips labels before local training.
    
    Maps to: T-1 (Model Poisoning via Gradient Manipulation)
    Detection: Gate 4 (Statistical Bounds), Gate 5 (Behavioral Consistency), Gate 6 (Poison Detection)
    """
    
    def __init__(
        self,
        flip_ratio: float = 1.0,
        source_class: Optional[int] = None,
        target_class: int = 0,
        seed: int = 42
    ):
        self.flip_ratio = flip_ratio
        self.source_class = source_class  # None = flip all classes
        self.target_class = target_class
        self.rng = np.random.RandomState(seed)
    
    def apply(self, labels: torch.Tensor) -> torch.Tensor:
        """Flip labels in the dataset."""
        flipped = labels.clone()
        num_classes = int(labels.max()) + 1
        
        if self.source_class is not None:
            mask = labels == self.source_class
        else:
            mask = torch.ones(len(labels), dtype=torch.bool)
        
        # Apply flip_ratio — only flip a fraction of eligible labels
        indices = torch.where(mask)[0]
        n_flip = int(len(indices) * self.flip_ratio)
        flip_indices = indices[self.rng.choice(len(indices), n_flip, replace=False)]
        
        # Flip to random other class or specific target
        for idx in flip_indices:
            if self.target_class is not None:
                flipped[idx] = self.target_class
            else:
                new_label = self.rng.randint(0, num_classes)
                while new_label == labels[idx]:
                    new_label = self.rng.randint(0, num_classes)
                flipped[idx] = new_label
        
        return flipped


class GradientScalingAttack:
    """
    Gradient scaling attack: malicious node scales gradients to amplify impact.
    
    Maps to: T-1 (Model Poisoning via Gradient Manipulation)
    Detection: Gate 4 (Statistical Bounds — magnitude check)
    """
    
    def __init__(self, scale_factor: float = 10.0):
        self.scale_factor = scale_factor
    
    def apply(self, model_update: Dict[str, torch.Tensor]) -> Dict[str, torch.Tensor]:
        """Scale all gradient values by the attack factor."""
        return {
            key: param * self.scale_factor
            for key, param in model_update.items()
        }


class BackdoorAttack:
    """
    Backdoor attack: inject a trigger pattern that causes misclassification.
    
    Maps to: T-1 (Model Poisoning — more sophisticated variant)
    Detection: Gate 6 (Poison Signature Detection)
    """
    
    def __init__(
        self,
        trigger_feature_indices: list,
        trigger_values: list,
        target_class: int = 0,
        poison_ratio: float = 0.1,
        seed: int = 42
    ):
        self.trigger_feature_indices = trigger_feature_indices
        self.trigger_values = trigger_values
        self.target_class = target_class
        self.poison_ratio = poison_ratio
        self.rng = np.random.RandomState(seed)
    
    def apply(
        self,
        features: torch.Tensor,
        labels: torch.Tensor
    ) -> tuple:
        """Inject backdoor trigger into a fraction of samples."""
        poisoned_features = features.clone()
        poisoned_labels = labels.clone()
        
        n_poison = int(len(features) * self.poison_ratio)
        poison_indices = self.rng.choice(len(features), n_poison, replace=False)
        
        for idx in poison_indices:
            for feat_idx, feat_val in zip(
                self.trigger_feature_indices, self.trigger_values
            ):
                poisoned_features[idx, feat_idx] = feat_val
            poisoned_labels[idx] = self.target_class
        
        return poisoned_features, poisoned_labels


class GradientInversionAttack:
    """
    Gradient inversion: attempt to reconstruct training data from shared gradients.
    
    Maps to: T-8 (Model Inversion / Data Leakage)
    Note: This is a PRIVACY attack, not a poisoning attack.
    Used to evaluate whether ZT controls limit gradient exposure.
    """
    
    def __init__(self, num_iterations: int = 300, lr: float = 0.1):
        self.num_iterations = num_iterations
        self.lr = lr
    
    def reconstruct(
        self,
        model: torch.nn.Module,
        shared_gradients: Dict[str, torch.Tensor],
        input_shape: tuple,
        device: str = "cpu"
    ) -> torch.Tensor:
        """
        Attempt to reconstruct input data from shared gradients.
        Uses the DLG (Deep Leakage from Gradients) approach.
        """
        dummy_data = torch.randn(1, *input_shape, device=device, requires_grad=True)
        dummy_label = torch.randn(1, model.output_dim if hasattr(model, 'output_dim') else 15, device=device, requires_grad=True)
        
        optimizer = torch.optim.LBFGS([dummy_data, dummy_label], lr=self.lr)
        
        for _ in range(self.num_iterations):
            def closure():
                optimizer.zero_grad()
                # Forward pass with dummy data
                pred = model(dummy_data)
                loss = torch.nn.functional.cross_entropy(pred, dummy_label.argmax(dim=1))
                
                # Compute gradients of dummy data
                dummy_grads = torch.autograd.grad(
                    loss, model.parameters(), create_graph=True
                )
                
                # Minimize distance between dummy gradients and shared gradients
                grad_diff = 0
                for dg, (name, sg) in zip(dummy_grads, shared_gradients.items()):
                    grad_diff += ((dg - sg) ** 2).sum()
                
                grad_diff.backward()
                return grad_diff
            
            optimizer.step(closure)
        
        return dummy_data.detach()
