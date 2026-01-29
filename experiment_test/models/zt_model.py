"""
Lightweight Model Implementations for ZT-AISDLC Experiment Prototype
====================================================================
Provides configurable models that can scale from laptop to lab.

Architecture options:
- "simple": Fast feedforward network for pipeline testing
- "lstm": LSTM-based sequence classifier
- "transformer": Full transformer (for lab scale)

When scaling to lab:
- Increase hidden_size (128 -> 512+)
- Increase num_layers (2 -> 6+)
- Switch architecture to "transformer"
"""

import time
from dataclasses import dataclass
from typing import Optional, Dict, Any, Tuple, List

import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import DataLoader
from torch.cuda.amp import autocast, GradScaler


@dataclass
class ModelConfig:
    """Model configuration from YAML config."""
    architecture: str = "simple"
    hidden_size: int = 128
    num_layers: int = 2
    num_heads: int = 4
    dropout: float = 0.1
    vocab_size: int = 10000
    max_seq_length: int = 128
    use_gpu: str = "auto"  # "auto", True, False
    use_amp: bool = True
    num_classes: int = 2  # Binary classification: vulnerable or not


def get_device(use_gpu: str = "auto") -> torch.device:
    """
    Get the appropriate device (CPU/GPU).
    
    Args:
        use_gpu: "auto" to detect, True to force GPU, False for CPU
    
    Returns:
        torch.device for computation
    """
    if use_gpu == "auto":
        if torch.cuda.is_available():
            device = torch.device("cuda")
            print(f"Using GPU: {torch.cuda.get_device_name(0)}")
            print(f"GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")
        else:
            device = torch.device("cpu")
            print("CUDA not available, using CPU")
    elif use_gpu is True or use_gpu == "true":
        if not torch.cuda.is_available():
            raise RuntimeError("GPU requested but CUDA is not available")
        device = torch.device("cuda")
    else:
        device = torch.device("cpu")
        print("Using CPU (GPU disabled in config)")
    
    return device


class SimpleClassifier(nn.Module):
    """
    Simple feedforward classifier for fast pipeline testing.
    
    Use this for:
    - Quick iteration on laptop
    - Validating data pipeline
    - Debugging experiment flow
    
    NOT recommended for final results - use transformer for accuracy.
    """
    
    def __init__(self, config: ModelConfig):
        super().__init__()
        self.config = config
        
        # Embedding layer
        self.embedding = nn.Embedding(
            config.vocab_size,
            config.hidden_size,
            padding_idx=0
        )
        
        # Simple feedforward layers
        self.fc_layers = nn.Sequential(
            nn.Linear(config.hidden_size, config.hidden_size),
            nn.ReLU(),
            nn.Dropout(config.dropout),
            nn.Linear(config.hidden_size, config.hidden_size // 2),
            nn.ReLU(),
            nn.Dropout(config.dropout),
        )
        
        # Classification head
        self.classifier = nn.Linear(config.hidden_size // 2, config.num_classes)
    
    def forward(self, input_ids: torch.Tensor) -> torch.Tensor:
        """
        Forward pass.
        
        Args:
            input_ids: [batch_size, seq_length] token indices
            
        Returns:
            logits: [batch_size, num_classes]
        """
        # Embed tokens
        embedded = self.embedding(input_ids)  # [batch, seq, hidden]
        
        # Global average pooling over sequence
        pooled = embedded.mean(dim=1)  # [batch, hidden]
        
        # Feedforward
        features = self.fc_layers(pooled)
        
        # Classify
        logits = self.classifier(features)
        
        return logits


class LSTMClassifier(nn.Module):
    """
    LSTM-based classifier for sequence modeling.
    
    Better than SimpleClassifier for capturing sequential patterns.
    Good balance of speed and accuracy for laptop testing.
    """
    
    def __init__(self, config: ModelConfig):
        super().__init__()
        self.config = config
        
        # Embedding layer
        self.embedding = nn.Embedding(
            config.vocab_size,
            config.hidden_size,
            padding_idx=0
        )
        
        # Bidirectional LSTM
        self.lstm = nn.LSTM(
            input_size=config.hidden_size,
            hidden_size=config.hidden_size // 2,
            num_layers=config.num_layers,
            batch_first=True,
            bidirectional=True,
            dropout=config.dropout if config.num_layers > 1 else 0
        )
        
        # Classification head
        self.dropout = nn.Dropout(config.dropout)
        self.classifier = nn.Linear(config.hidden_size, config.num_classes)
    
    def forward(self, input_ids: torch.Tensor) -> torch.Tensor:
        """Forward pass."""
        # Embed tokens
        embedded = self.embedding(input_ids)  # [batch, seq, hidden]
        
        # LSTM encoding
        lstm_out, (hidden, _) = self.lstm(embedded)
        
        # Concatenate final hidden states from both directions
        hidden_concat = torch.cat((hidden[-2], hidden[-1]), dim=1)
        
        # Classify
        dropped = self.dropout(hidden_concat)
        logits = self.classifier(dropped)
        
        return logits


class TransformerClassifier(nn.Module):
    """
    Transformer-based classifier for best accuracy.
    
    Use this for:
    - Final lab experiments
    - When accuracy matters more than speed
    
    Requires more GPU memory - reduce batch_size if needed.
    
    For scaling to lab:
    - Increase hidden_size (128 -> 512)
    - Increase num_layers (2 -> 6)
    - Increase num_heads (4 -> 8)
    """
    
    def __init__(self, config: ModelConfig):
        super().__init__()
        self.config = config
        
        # Embedding layers
        self.token_embedding = nn.Embedding(
            config.vocab_size,
            config.hidden_size,
            padding_idx=0
        )
        self.position_embedding = nn.Embedding(
            config.max_seq_length,
            config.hidden_size
        )
        
        # Transformer encoder
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=config.hidden_size,
            nhead=config.num_heads,
            dim_feedforward=config.hidden_size * 4,
            dropout=config.dropout,
            batch_first=True
        )
        self.transformer = nn.TransformerEncoder(
            encoder_layer,
            num_layers=config.num_layers
        )
        
        # Classification head
        self.dropout = nn.Dropout(config.dropout)
        self.classifier = nn.Linear(config.hidden_size, config.num_classes)
        
        # Initialize weights
        self._init_weights()
    
    def _init_weights(self):
        """Initialize weights for stable training."""
        for module in self.modules():
            if isinstance(module, nn.Linear):
                nn.init.xavier_uniform_(module.weight)
                if module.bias is not None:
                    nn.init.zeros_(module.bias)
            elif isinstance(module, nn.Embedding):
                nn.init.normal_(module.weight, std=0.02)
    
    def forward(
        self,
        input_ids: torch.Tensor,
        attention_mask: Optional[torch.Tensor] = None
    ) -> torch.Tensor:
        """
        Forward pass.
        
        Args:
            input_ids: [batch_size, seq_length] token indices
            attention_mask: Optional mask for padding tokens
            
        Returns:
            logits: [batch_size, num_classes]
        """
        batch_size, seq_length = input_ids.shape
        
        # Create position indices
        positions = torch.arange(seq_length, device=input_ids.device)
        positions = positions.unsqueeze(0).expand(batch_size, -1)
        
        # Embed tokens and positions
        token_emb = self.token_embedding(input_ids)
        pos_emb = self.position_embedding(positions)
        embedded = token_emb + pos_emb
        
        # Create padding mask if not provided
        if attention_mask is None:
            attention_mask = (input_ids != 0).float()
        
        # Convert to transformer format (True = masked/ignored)
        src_key_padding_mask = (attention_mask == 0)
        
        # Transformer encoding
        encoded = self.transformer(
            embedded,
            src_key_padding_mask=src_key_padding_mask
        )
        
        # Pool: take [CLS] token (first position)
        pooled = encoded[:, 0, :]
        
        # Classify
        dropped = self.dropout(pooled)
        logits = self.classifier(dropped)
        
        return logits


def create_model(config: ModelConfig, device: torch.device) -> nn.Module:
    """
    Factory function to create model based on config.
    
    Args:
        config: ModelConfig with architecture settings
        device: torch.device for model placement
        
    Returns:
        Initialized model on specified device
    """
    architecture = config.architecture.lower()
    
    if architecture == "simple":
        print("Creating SimpleClassifier (fast, for pipeline testing)")
        model = SimpleClassifier(config)
    elif architecture == "lstm":
        print("Creating LSTMClassifier (balanced speed/accuracy)")
        model = LSTMClassifier(config)
    elif architecture == "transformer":
        print("Creating TransformerClassifier (best accuracy, slower)")
        model = TransformerClassifier(config)
    else:
        raise ValueError(f"Unknown architecture: {architecture}")
    
    model = model.to(device)
    
    # Print model size
    num_params = sum(p.numel() for p in model.parameters())
    print(f"Model parameters: {num_params:,}")
    
    return model


class Trainer:
    """
    Training loop with GPU optimization and early stopping.
    
    Features:
    - Automatic mixed precision (AMP) for faster training
    - Gradient accumulation for larger effective batches
    - Early stopping to prevent overfitting
    - Checkpoint saving
    """
    
    def __init__(
        self,
        model: nn.Module,
        device: torch.device,
        learning_rate: float = 0.001,
        weight_decay: float = 0.01,
        use_amp: bool = True,
        gradient_accumulation: int = 1,
        early_stopping_patience: int = 3
    ):
        self.model = model
        self.device = device
        self.use_amp = use_amp and device.type == "cuda"
        self.gradient_accumulation = gradient_accumulation
        self.early_stopping_patience = early_stopping_patience
        
        # Optimizer
        self.optimizer = torch.optim.AdamW(
            model.parameters(),
            lr=learning_rate,
            weight_decay=weight_decay
        )
        
        # Loss function
        self.criterion = nn.CrossEntropyLoss()
        
        # AMP scaler for mixed precision
        self.scaler = GradScaler() if self.use_amp else None
        
        # Metrics tracking
        self.train_losses: List[float] = []
        self.val_losses: List[float] = []
        self.val_accuracies: List[float] = []
        
        # Early stopping
        self.best_val_loss = float("inf")
        self.patience_counter = 0
    
    def train_epoch(self, dataloader: DataLoader) -> Dict[str, float]:
        """Train for one epoch."""
        self.model.train()
        total_loss = 0.0
        total_correct = 0
        total_samples = 0
        
        self.optimizer.zero_grad()
        
        for batch_idx, batch in enumerate(dataloader):
            input_ids = batch["input_ids"].to(self.device)
            labels = batch["label"].to(self.device)
            
            # Forward pass with optional AMP
            if self.use_amp:
                with autocast():
                    logits = self.model(input_ids)
                    loss = self.criterion(logits, labels)
                    loss = loss / self.gradient_accumulation
                
                # Backward pass with scaling
                self.scaler.scale(loss).backward()
                
                # Optimizer step with gradient accumulation
                if (batch_idx + 1) % self.gradient_accumulation == 0:
                    self.scaler.step(self.optimizer)
                    self.scaler.update()
                    self.optimizer.zero_grad()
            else:
                logits = self.model(input_ids)
                loss = self.criterion(logits, labels)
                loss = loss / self.gradient_accumulation
                loss.backward()
                
                if (batch_idx + 1) % self.gradient_accumulation == 0:
                    self.optimizer.step()
                    self.optimizer.zero_grad()
            
            # Track metrics
            total_loss += loss.item() * self.gradient_accumulation
            predictions = logits.argmax(dim=1)
            total_correct += (predictions == labels).sum().item()
            total_samples += labels.size(0)
        
        avg_loss = total_loss / len(dataloader)
        accuracy = total_correct / total_samples if total_samples > 0 else 0
        
        return {"loss": avg_loss, "accuracy": accuracy}
    
    @torch.no_grad()
    def evaluate(self, dataloader: DataLoader) -> Dict[str, float]:
        """Evaluate on validation/test set."""
        self.model.eval()
        total_loss = 0.0
        total_correct = 0
        total_samples = 0
        
        for batch in dataloader:
            input_ids = batch["input_ids"].to(self.device)
            labels = batch["label"].to(self.device)
            
            if self.use_amp:
                with autocast():
                    logits = self.model(input_ids)
                    loss = self.criterion(logits, labels)
            else:
                logits = self.model(input_ids)
                loss = self.criterion(logits, labels)
            
            total_loss += loss.item()
            predictions = logits.argmax(dim=1)
            total_correct += (predictions == labels).sum().item()
            total_samples += labels.size(0)
        
        avg_loss = total_loss / len(dataloader) if len(dataloader) > 0 else 0
        accuracy = total_correct / total_samples if total_samples > 0 else 0
        
        return {"loss": avg_loss, "accuracy": accuracy}
    
    def train(
        self,
        train_loader: DataLoader,
        val_loader: DataLoader,
        num_epochs: int,
        verbose: bool = True
    ) -> Dict[str, Any]:
        """
        Full training loop.
        
        Returns:
            Training history and final metrics
        """
        start_time = time.time()
        
        for epoch in range(num_epochs):
            epoch_start = time.time()
            
            # Train
            train_metrics = self.train_epoch(train_loader)
            self.train_losses.append(train_metrics["loss"])
            
            # Validate
            val_metrics = self.evaluate(val_loader)
            self.val_losses.append(val_metrics["loss"])
            self.val_accuracies.append(val_metrics["accuracy"])
            
            epoch_time = time.time() - epoch_start
            
            if verbose:
                print(f"Epoch {epoch + 1}/{num_epochs} ({epoch_time:.1f}s) | "
                      f"Train Loss: {train_metrics['loss']:.4f} | "
                      f"Val Loss: {val_metrics['loss']:.4f} | "
                      f"Val Acc: {val_metrics['accuracy']:.4f}")
            
            # Early stopping check
            if val_metrics["loss"] < self.best_val_loss:
                self.best_val_loss = val_metrics["loss"]
                self.patience_counter = 0
            else:
                self.patience_counter += 1
                
                if self.patience_counter >= self.early_stopping_patience:
                    print(f"Early stopping triggered at epoch {epoch + 1}")
                    break
        
        total_time = time.time() - start_time
        
        return {
            "total_time_seconds": total_time,
            "epochs_completed": len(self.train_losses),
            "final_train_loss": self.train_losses[-1],
            "final_val_loss": self.val_losses[-1],
            "final_val_accuracy": self.val_accuracies[-1],
            "best_val_loss": self.best_val_loss,
            "train_loss_history": self.train_losses,
            "val_loss_history": self.val_losses,
            "val_accuracy_history": self.val_accuracies,
        }
    
    def save_checkpoint(self, path: str):
        """Save model checkpoint."""
        torch.save({
            "model_state_dict": self.model.state_dict(),
            "optimizer_state_dict": self.optimizer.state_dict(),
            "train_losses": self.train_losses,
            "val_losses": self.val_losses,
            "val_accuracies": self.val_accuracies,
        }, path)
        print(f"Checkpoint saved to {path}")
    
    def load_checkpoint(self, path: str):
        """Load model checkpoint."""
        checkpoint = torch.load(path, map_location=self.device)
        self.model.load_state_dict(checkpoint["model_state_dict"])
        self.optimizer.load_state_dict(checkpoint["optimizer_state_dict"])
        self.train_losses = checkpoint.get("train_losses", [])
        self.val_losses = checkpoint.get("val_losses", [])
        self.val_accuracies = checkpoint.get("val_accuracies", [])
        print(f"Checkpoint loaded from {path}")
