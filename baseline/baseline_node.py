"""
Baseline Edge Node — No Zero-Trust Identity.

Minimal edge node for baseline FedAvg experiments.
No certificate, no attestation, no update signing.
"""

import torch
import torch.nn as nn
from typing import Dict, Tuple, Optional


class BaselineEdgeNode:
    """
    Federated edge node without Zero-Trust controls.
    
    CRITICAL DIFFERENCE from ZT EdgeNode:
    - No NodeIdentity (no certificate, no attestation)
    - No UpdateSigner (no HMAC signatures on updates)
    - No heartbeat or health reporting
    - No trust-aware participation levels
    """
    
    def __init__(
        self,
        node_id: str,
        model: nn.Module,
        train_data: Tuple[torch.Tensor, torch.Tensor],
        device: str = "cpu",
        learning_rate: float = 0.01,
        batch_size: int = 64
    ):
        self.node_id = node_id
        self.model = model.to(device)
        self.train_data = train_data
        self.device = device
        self.lr = learning_rate
        self.batch_size = batch_size
        self.optimizer = torch.optim.SGD(
            self.model.parameters(), lr=learning_rate, momentum=0.9
        )
        self.criterion = nn.CrossEntropyLoss()
    
    def set_global_model(self, state_dict: dict):
        """Receive global model (no signature verification)."""
        self.model.load_state_dict(state_dict)
    
    def train_local(self, epochs: int = 1) -> Dict[str, torch.Tensor]:
        """
        Train on local data and return model update.
        No signing, no attestation, no integrity metadata.
        """
        self.model.train()
        features, labels = self.train_data
        features = features.to(self.device)
        labels = labels.to(self.device)
        
        dataset = torch.utils.data.TensorDataset(features, labels)
        loader = torch.utils.data.DataLoader(
            dataset, batch_size=self.batch_size, shuffle=True
        )
        
        for _ in range(epochs):
            for batch_X, batch_y in loader:
                self.optimizer.zero_grad()
                outputs = self.model(batch_X)
                loss = self.criterion(outputs, batch_y)
                loss.backward()
                self.optimizer.step()
        
        # Return raw model state (unsigned)
        return {k: v.clone() for k, v in self.model.state_dict().items()}
    
    def evaluate(
        self, test_data: Tuple[torch.Tensor, torch.Tensor]
    ) -> float:
        """Evaluate model on test data."""
        self.model.eval()
        features, labels = test_data
        features = features.to(self.device)
        labels = labels.to(self.device)
        
        with torch.no_grad():
            outputs = self.model(features)
            preds = outputs.argmax(dim=1)
            accuracy = (preds == labels).float().mean().item()
        
        return accuracy
