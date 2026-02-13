"""
Federated Averaging (FedAvg) Server
====================================
Implements the aggregation loop from McMahan et al. (2017).

    McMahan, B., Moore, E., Ramage, D., Hampson, S., & y Arcas, B. A. (2017).
    Communication-efficient learning of deep networks from decentralized data.
    In AISTATS.

Protocol
--------
1. Server initialises global model and distributes to clients.
2. Each client trains locally for E epochs on its partition.
3. Clients sign their updates (see secure_aggregation.py) and upload.
4. Server verifies signatures, runs Byzantine detection, aggregates
   via weighted average (weight = num_local_samples).
5. Server distributes new global model; repeat for R rounds.

This implementation is **transport-agnostic** – it can be driven via
HTTP (Docker containers), Flower, or direct function calls for testing.
"""

from __future__ import annotations

import copy
import io
import hashlib
import time
from collections import OrderedDict
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

import torch
import numpy as np
import structlog

from .secure_aggregation import (
    SignedModelUpdate,
    ModelSigner,
    detect_byzantine_updates,
    add_gaussian_dp_noise,
)

logger = structlog.get_logger()


@dataclass
class FedRoundResult:
    """Result of a single FedAvg round."""
    round_number: int
    num_participants: int
    num_rejected: int
    global_model_hash: str
    client_metrics: Dict[str, Dict]
    aggregation_time_ms: float
    byzantine_nodes: List[str]


class FedAvgServer:
    """
    FedAvg aggregation server.

    Parameters
    ----------
    global_model : torch.nn.Module
        Initial global model (will be deep-copied).
    min_clients : int
        Minimum clients per round (others are dropped).
    dp_noise_multiplier : float
        If > 0, Gaussian DP noise is applied after aggregation.
    dp_max_grad_norm : float
        Clipping norm for DP.
    byzantine_z_threshold : float
        Z-score threshold for Byzantine detection.
    node_public_keys : dict
        Mapping ``{node_id: public_key_hex}`` for signature verification.
    """

    def __init__(
        self,
        global_model: torch.nn.Module,
        min_clients: int = 2,
        dp_noise_multiplier: float = 0.0,
        dp_max_grad_norm: float = 1.0,
        byzantine_z_threshold: float = 3.0,
        node_public_keys: Optional[Dict[str, str]] = None,
    ):
        self.global_state = copy.deepcopy(global_model.state_dict())
        self._model_template = global_model
        self.min_clients = min_clients
        self.dp_noise_multiplier = dp_noise_multiplier
        self.dp_max_grad_norm = dp_max_grad_norm
        self.byz_z = byzantine_z_threshold
        self.node_keys = node_public_keys or {}
        self.round_number = 0
        self.history: List[FedRoundResult] = []
        self._signer = ModelSigner()  # server's own key

    @property
    def global_model_hash(self) -> str:
        buf = io.BytesIO()
        torch.save(self.global_state, buf)
        return hashlib.sha256(buf.getvalue()).hexdigest()

    def get_global_state_bytes(self) -> bytes:
        buf = io.BytesIO()
        torch.save(self.global_state, buf)
        return buf.getvalue()

    # ------------------------------------------------------------------
    # Aggregation
    # ------------------------------------------------------------------

    def aggregate_round(
        self, updates: List[SignedModelUpdate]
    ) -> FedRoundResult:
        """
        Run one FedAvg aggregation round.

        Steps:
        1. Verify signatures
        2. Byzantine detection
        3. Weighted average
        4. Optional DP noise
        5. Update global state
        """
        t0 = time.time()
        self.round_number += 1

        # ---- 1. Signature verification ------------------------------------
        verified: List[SignedModelUpdate] = []
        for u in updates:
            pk = self.node_keys.get(u.node_id)
            if pk:
                if self._signer.verify_update(u, pk):
                    verified.append(u)
                else:
                    logger.warning(
                        "Update rejected (bad signature)",
                        node=u.node_id,
                        round=self.round_number,
                    )
            else:
                # Unknown node key – accept in experiment mode with warning
                logger.warning(
                    "No public key for node; accepting for experiment",
                    node=u.node_id,
                )
                verified.append(u)

        rejected = len(updates) - len(verified)

        # ---- 2. Byzantine detection ---------------------------------------
        byzantine = detect_byzantine_updates(verified, self.byz_z)
        clean = [u for u in verified if u.node_id not in byzantine]

        if len(clean) < self.min_clients:
            logger.error(
                "Insufficient clean clients",
                clean=len(clean),
                min=self.min_clients,
            )
            return FedRoundResult(
                round_number=self.round_number,
                num_participants=0,
                num_rejected=len(updates),
                global_model_hash=self.global_model_hash,
                client_metrics={},
                aggregation_time_ms=(time.time() - t0) * 1000,
                byzantine_nodes=byzantine,
            )

        # ---- 3. Weighted FedAvg -------------------------------------------
        total_samples = sum(u.num_samples for u in clean)
        new_state = OrderedDict()

        for key in self.global_state:
            weighted_sum = None
            for u in clean:
                sd = torch.load(io.BytesIO(u.state_dict_bytes), weights_only=False)
                w = u.num_samples / total_samples
                val = sd[key].float() * w
                weighted_sum = val if weighted_sum is None else weighted_sum + val
            new_state[key] = weighted_sum

        # ---- 4. Optional DP noise -----------------------------------------
        if self.dp_noise_multiplier > 0:
            new_state = add_gaussian_dp_noise(
                new_state,
                noise_multiplier=self.dp_noise_multiplier,
                max_grad_norm=self.dp_max_grad_norm,
                num_samples=total_samples,
            )

        # ---- 5. Update global state ---------------------------------------
        self.global_state = new_state

        client_metrics = {u.node_id: u.metrics for u in clean}
        elapsed = (time.time() - t0) * 1000

        result = FedRoundResult(
            round_number=self.round_number,
            num_participants=len(clean),
            num_rejected=rejected + len(byzantine),
            global_model_hash=self.global_model_hash,
            client_metrics=client_metrics,
            aggregation_time_ms=elapsed,
            byzantine_nodes=byzantine,
        )
        self.history.append(result)

        logger.info(
            "FedAvg round complete",
            round=self.round_number,
            participants=len(clean),
            rejected=rejected,
            byzantine=len(byzantine),
            time_ms=round(elapsed, 1),
        )

        return result
