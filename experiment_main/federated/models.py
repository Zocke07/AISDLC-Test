"""
Federated Learning Models
==========================
Neural-network architectures for FL experiments.

These are intentionally lightweight so that training is feasible on
edge-class hardware within the thesis experiment timeframe.
"""

from __future__ import annotations

import torch
import torch.nn as nn
import torch.nn.functional as F


class CodeClassifier(nn.Module):
    """
    Text-classification model used in Experiment B (artefact integrity)
    and Experiment C (threat detection).

    Architecture: 1-D CNN over character-level embeddings.
    Chosen because:
    - Small enough for edge training (< 500 K params)
    - Adequate for short-text classification (prompt injection, code type)
    - Reproducible across heterogeneous edge hardware
    """

    def __init__(
        self,
        vocab_size: int = 256,        # byte-level encoding
        embed_dim: int = 32,
        num_filters: int = 64,
        filter_sizes: tuple = (3, 4, 5),
        num_classes: int = 2,
        dropout: float = 0.3,
    ):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embed_dim, padding_idx=0)
        self.convs = nn.ModuleList([
            nn.Conv1d(embed_dim, num_filters, fs) for fs in filter_sizes
        ])
        self.dropout = nn.Dropout(dropout)
        self.fc = nn.Linear(num_filters * len(filter_sizes), num_classes)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (batch, seq_len) of ints
        x = self.embedding(x)            # (batch, seq_len, embed_dim)
        x = x.permute(0, 2, 1)           # (batch, embed_dim, seq_len)
        pooled = []
        for conv in self.convs:
            c = F.relu(conv(x))           # (batch, num_filters, *)
            c = F.adaptive_max_pool1d(c, 1).squeeze(-1)
            pooled.append(c)
        x = torch.cat(pooled, dim=1)      # (batch, num_filters * n)
        x = self.dropout(x)
        return self.fc(x)


class ThreatDetector(nn.Module):
    """
    Multi-label threat classifier aligned with OWASP LLM Top 10.
    10 output neurons – one per OWASP category.
    """

    CATEGORIES = [
        "prompt_injection",
        "insecure_output",
        "data_poisoning",
        "model_dos",
        "supply_chain",
        "data_extraction",
        "plugin_exploit",
        "excessive_agency",
        "overreliance",
        "model_theft",
    ]

    def __init__(
        self,
        vocab_size: int = 256,
        embed_dim: int = 32,
        hidden_dim: int = 128,
        num_classes: int = 10,
        dropout: float = 0.3,
    ):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embed_dim, padding_idx=0)
        self.lstm = nn.LSTM(
            embed_dim, hidden_dim, batch_first=True, bidirectional=True
        )
        self.dropout = nn.Dropout(dropout)
        self.fc = nn.Linear(hidden_dim * 2, num_classes)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.embedding(x)
        output, (h, _) = self.lstm(x)
        # Concatenate final forward + backward hidden states
        h = torch.cat([h[-2], h[-1]], dim=1)
        h = self.dropout(h)
        return self.fc(h)  # raw logits; apply sigmoid for multi-label


# ---- Utility: byte-level tokeniser ----

def byte_tokenise(text: str, max_len: int = 512) -> torch.Tensor:
    """Convert text to byte-level tensor (0-padded)."""
    encoded = list(text.encode("utf-8", errors="replace"))[:max_len]
    padded = encoded + [0] * (max_len - len(encoded))
    return torch.tensor(padded, dtype=torch.long)


def batch_byte_tokenise(texts: list, max_len: int = 512) -> torch.Tensor:
    """Batch tokenise a list of strings."""
    return torch.stack([byte_tokenise(t, max_len) for t in texts])
