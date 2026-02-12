"""
ZT-AI-SDLC Edge Node

Local training client for federated learning.
Runs inside a Docker container simulating an edge device.
"""

import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
import logging
from typing import Dict, Optional, Tuple

logger = logging.getLogger("zt-ai-sdlc.edge_node")


class EdgeNode:
    """
    Federated edge node — performs local training and produces signed updates.
    
    In ZT-AI-SDLC:
    - Node has a cryptographic identity (certificate + keypair)
    - Local model updates are signed before submission
    - Node must re-authenticate each round via heartbeat
    """

    def __init__(
        self,
        node_id: str,
        model: nn.Module,
        train_loader: DataLoader,
        device: str = "cpu",
        learning_rate: float = 0.01,
        local_epochs: int = 1,
    ):
        self.node_id = node_id
        self.model = model.to(device)
        self.train_loader = train_loader
        self.device = device
        self.learning_rate = learning_rate
        self.local_epochs = local_epochs
        self.optimizer = optim.SGD(self.model.parameters(), lr=learning_rate)
        self.criterion = nn.CrossEntropyLoss()

        # Identity attributes (set during registration)
        self.certificate = None
        self.private_key = None
        self.is_registered = False

    def set_global_model(self, global_params: Dict[str, np.ndarray]):
        """Load global model parameters from aggregation server."""
        state_dict = {
            k: torch.tensor(v, dtype=torch.float32).to(self.device)
            for k, v in global_params.items()
        }
        self.model.load_state_dict(state_dict)

    def train_local(self) -> Dict[str, np.ndarray]:
        """
        Perform local training and return model update (gradient).
        
        Returns:
            Dict mapping parameter name → gradient (as numpy array)
        """
        # Save initial parameters
        initial_params = {
            k: v.clone().detach().cpu().numpy()
            for k, v in self.model.state_dict().items()
        }

        self.model.train()
        total_loss = 0.0
        num_batches = 0

        for epoch in range(self.local_epochs):
            for batch_idx, (data, target) in enumerate(self.train_loader):
                data, target = data.to(self.device), target.to(self.device)
                self.optimizer.zero_grad()
                output = self.model(data)
                loss = self.criterion(output, target)
                loss.backward()
                self.optimizer.step()
                total_loss += loss.item()
                num_batches += 1

        # Compute update (difference from initial parameters)
        update = {}
        for k, v in self.model.state_dict().items():
            update[k] = v.detach().cpu().numpy() - initial_params[k]

        avg_loss = total_loss / max(num_batches, 1)
        logger.info(
            f"Node {self.node_id}: local training complete "
            f"({self.local_epochs} epochs, loss={avg_loss:.4f})"
        )
        return update

    def flatten_update(self, update: Dict[str, np.ndarray]) -> np.ndarray:
        """Flatten parameter update dict to single vector."""
        return np.concatenate([v.flatten() for v in update.values()])

    def unflatten_update(
        self, flat_update: np.ndarray, template: Dict[str, np.ndarray]
    ) -> Dict[str, np.ndarray]:
        """Unflatten vector back to parameter dict using template shapes."""
        result = {}
        offset = 0
        for k, v in template.items():
            size = v.size
            result[k] = flat_update[offset: offset + size].reshape(v.shape)
            offset += size
        return result

    def evaluate(self, test_loader: DataLoader) -> Tuple[float, float]:
        """Evaluate model on test data. Returns (accuracy, loss)."""
        self.model.eval()
        correct = 0
        total = 0
        total_loss = 0.0
        
        with torch.no_grad():
            for data, target in test_loader:
                data, target = data.to(self.device), target.to(self.device)
                output = self.model(data)
                loss = self.criterion(output, target)
                total_loss += loss.item()
                _, predicted = output.max(1)
                total += target.size(0)
                correct += predicted.eq(target).sum().item()

        accuracy = correct / max(total, 1)
        avg_loss = total_loss / max(len(test_loader), 1)
        return accuracy, avg_loss
