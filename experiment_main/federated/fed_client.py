"""
Federated Learning Edge Client
================================
Performs local training on a data partition, then creates a signed
model update for the aggregation server.
"""

from __future__ import annotations

import copy
import time
from typing import Dict, List, Optional, Tuple

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset

import structlog

from .secure_aggregation import ModelSigner, SignedModelUpdate
from .models import byte_tokenise, batch_byte_tokenise

logger = structlog.get_logger()


class FedClient:
    """
    Edge-node FL client.

    Holds a local copy of the global model and trains on a local partition
    before signing and uploading the updated weights.
    """

    def __init__(
        self,
        node_id: str,
        model: nn.Module,
        learning_rate: float = 1e-3,
        local_epochs: int = 3,
        batch_size: int = 32,
        device: str = "cpu",
    ):
        self.node_id = node_id
        self.model = copy.deepcopy(model).to(device)
        self.lr = learning_rate
        self.local_epochs = local_epochs
        self.batch_size = batch_size
        self.device = device
        self._signer = ModelSigner()

    @property
    def public_key_hex(self) -> str:
        return self._signer.public_key_hex

    def set_global_state(self, state_dict: dict):
        """Load global model weights from the server."""
        self.model.load_state_dict(state_dict)

    def train_local(
        self,
        texts: List[str],
        labels: List[int],
        round_number: int,
        max_len: int = 512,
    ) -> SignedModelUpdate:
        """
        Train locally on (texts, labels), then sign and return the update.

        Parameters
        ----------
        texts : list[str]
            Raw text inputs.
        labels : list[int]
            Integer class labels.
        round_number : int
            Current FL round.
        max_len : int
            Maximum sequence length for byte tokenisation.

        Returns
        -------
        SignedModelUpdate
            Signed, hashed model state dict ready for aggregation.
        """
        self.model.train()
        X = batch_byte_tokenise(texts, max_len).to(self.device)
        y = torch.tensor(labels, dtype=torch.long).to(self.device)

        dataset = TensorDataset(X, y)
        loader = DataLoader(dataset, batch_size=self.batch_size, shuffle=True)

        optimizer = optim.Adam(self.model.parameters(), lr=self.lr)
        criterion = nn.CrossEntropyLoss()

        total_loss = 0.0
        total_correct = 0
        total_samples = 0

        t0 = time.time()

        for epoch in range(self.local_epochs):
            for batch_x, batch_y in loader:
                optimizer.zero_grad()
                logits = self.model(batch_x)
                loss = criterion(logits, batch_y)
                loss.backward()
                optimizer.step()

                total_loss += loss.item() * len(batch_y)
                preds = logits.argmax(dim=1)
                total_correct += (preds == batch_y).sum().item()
                total_samples += len(batch_y)

        train_time = time.time() - t0
        avg_loss = total_loss / max(total_samples, 1)
        accuracy = total_correct / max(total_samples, 1)

        metrics = {
            "loss": round(avg_loss, 4),
            "accuracy": round(accuracy, 4),
            "train_time_s": round(train_time, 3),
            "num_samples": len(texts),
            "epochs": self.local_epochs,
        }

        logger.info(
            "Local training complete",
            node=self.node_id,
            round=round_number,
            loss=metrics["loss"],
            acc=metrics["accuracy"],
            time_s=metrics["train_time_s"],
        )

        # Sign the update
        update = self._signer.sign_state_dict(
            state_dict=self.model.state_dict(),
            node_id=self.node_id,
            round_number=round_number,
            num_samples=len(texts),
            metrics=metrics,
        )

        return update

    def evaluate(
        self,
        texts: List[str],
        labels: List[int],
        max_len: int = 512,
    ) -> Dict:
        """Evaluate the current model on a test set."""
        self.model.eval()
        X = batch_byte_tokenise(texts, max_len).to(self.device)
        y = torch.tensor(labels, dtype=torch.long).to(self.device)

        with torch.no_grad():
            logits = self.model(X)
            preds = logits.argmax(dim=1)
            correct = (preds == y).sum().item()

        return {
            "accuracy": round(correct / max(len(y), 1), 4),
            "num_samples": len(texts),
        }
