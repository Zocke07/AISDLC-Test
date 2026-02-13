"""
Network Realism Simulation
===========================
Inject WAN-realistic conditions into federated learning experiments:

- Latency injection (configurable per-link)
- Packet delay jitter
- Network partition simulation
- Node dropout (random client unavailability)

Methods:
1. ``tc`` (traffic control) via Docker exec for in-container injection
2. Python-level delay injection for transport-agnostic simulation
3. Stochastic dropout for client selection

These are applied *during* experiment runs so that convergence under
realistic conditions can be measured.
"""

from __future__ import annotations

import asyncio
import random
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

import structlog

logger = structlog.get_logger()


@dataclass
class NetworkProfile:
    """Configuration for a simulated WAN link."""
    name: str
    latency_ms: float = 50.0       # one-way latency
    jitter_ms: float = 10.0        # random jitter ±
    packet_loss_pct: float = 0.0   # percentage
    bandwidth_mbps: float = 100.0  # optional throttle


# Pre-defined profiles modelling real-world edge scenarios
PROFILES = {
    "lan": NetworkProfile("lan", latency_ms=1, jitter_ms=0.5),
    "metro": NetworkProfile("metro", latency_ms=10, jitter_ms=3),
    "regional": NetworkProfile("regional", latency_ms=50, jitter_ms=15, packet_loss_pct=0.1),
    "wan": NetworkProfile("wan", latency_ms=100, jitter_ms=30, packet_loss_pct=0.5),
    "satellite": NetworkProfile("satellite", latency_ms=300, jitter_ms=50, packet_loss_pct=1.0),
    "unstable": NetworkProfile("unstable", latency_ms=200, jitter_ms=100, packet_loss_pct=5.0),
}


class NetworkSimulator:
    """
    Inject network realism into FL round-trips.

    Can operate in two modes:
    1. **Python-level** (default): ``asyncio.sleep`` delays applied around
       HTTP calls.  Portable; no root privileges needed.
    2. **tc injection**: Applies ``tc qdisc`` rules inside Docker containers.
       Requires NET_ADMIN capability.
    """

    def __init__(
        self,
        node_profiles: Optional[Dict[str, NetworkProfile]] = None,
        dropout_rate: float = 0.0,
        partition_nodes: Optional[List[str]] = None,
        seed: int = 42,
    ):
        """
        Parameters
        ----------
        node_profiles : dict
            ``{node_id: NetworkProfile}``  If not given,
            all nodes get the "regional" profile.
        dropout_rate : float
            Probability [0,1] that a client drops out of a round.
        partition_nodes : list[str]
            Node IDs that are fully partitioned (cannot communicate).
        seed : int
            RNG seed for reproducibility.
        """
        self.profiles = node_profiles or {}
        self.dropout_rate = dropout_rate
        self.partition_nodes = set(partition_nodes or [])
        self._rng = random.Random(seed)
        self._partition_active = len(self.partition_nodes) > 0
        self._metrics: Dict[str, List[float]] = {}

    def get_profile(self, node_id: str) -> NetworkProfile:
        return self.profiles.get(node_id, PROFILES["regional"])

    # ---- Python-level delay injection ------------------------------------

    async def inject_delay(self, node_id: str) -> float:
        """
        Simulate one-way network delay for a node.
        Returns the actual delay applied (ms).
        """
        if node_id in self.partition_nodes:
            raise NetworkPartitionError(f"Node {node_id} is partitioned")

        profile = self.get_profile(node_id)
        jitter = self._rng.gauss(0, profile.jitter_ms)
        delay_ms = max(0, profile.latency_ms + jitter)
        await asyncio.sleep(delay_ms / 1000.0)

        self._metrics.setdefault(node_id, []).append(delay_ms)
        return delay_ms

    async def simulate_round_trip(self, node_id: str) -> float:
        """Simulate full round-trip (send + receive)."""
        d1 = await self.inject_delay(node_id)
        d2 = await self.inject_delay(node_id)
        return d1 + d2

    # ---- Dropout simulation -----------------------------------------------

    def select_participants(self, node_ids: List[str]) -> List[str]:
        """
        Select which clients participate this round.
        Drops out clients with probability ``dropout_rate`` and
        excludes partitioned nodes.
        """
        available = [
            n for n in node_ids
            if n not in self.partition_nodes
        ]
        if self.dropout_rate > 0:
            available = [
                n for n in available
                if self._rng.random() > self.dropout_rate
            ]
        return available

    # ---- tc-based (Docker container) injection ----------------------------

    @staticmethod
    async def apply_tc_rules(
        container_name: str,
        profile: NetworkProfile,
        interface: str = "eth0",
    ):
        """
        Apply ``tc`` netem rules inside a Docker container.
        Requires the container to have NET_ADMIN capability.
        """
        cmd = (
            f"docker exec {container_name} "
            f"tc qdisc replace dev {interface} root netem "
            f"delay {profile.latency_ms}ms {profile.jitter_ms}ms distribution normal "
            f"loss {profile.packet_loss_pct}%"
        )
        proc = await asyncio.create_subprocess_shell(
            cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        stdout, stderr = await proc.communicate()
        if proc.returncode != 0:
            logger.warning(
                "tc rule application failed",
                container=container_name,
                stderr=stderr.decode(),
            )
        else:
            logger.info(
                "tc rules applied",
                container=container_name,
                latency=profile.latency_ms,
                jitter=profile.jitter_ms,
            )

    @staticmethod
    async def clear_tc_rules(
        container_name: str, interface: str = "eth0"
    ):
        """Remove netem rules."""
        cmd = (
            f"docker exec {container_name} "
            f"tc qdisc del dev {interface} root netem"
        )
        proc = await asyncio.create_subprocess_shell(
            cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        await proc.communicate()

    # ---- Partition control -------------------------------------------------

    def partition_node(self, node_id: str):
        """Simulate a network partition for a node."""
        self.partition_nodes.add(node_id)
        self._partition_active = True
        logger.info("Node partitioned", node=node_id)

    def heal_partition(self, node_id: str):
        """Restore connectivity for a partitioned node."""
        self.partition_nodes.discard(node_id)
        self._partition_active = len(self.partition_nodes) > 0
        logger.info("Partition healed", node=node_id)

    # ---- Metrics -----------------------------------------------------------

    def get_delay_stats(self) -> Dict:
        """Return delay statistics per node."""
        import numpy as np
        stats = {}
        for node, delays in self._metrics.items():
            arr = np.array(delays)
            stats[node] = {
                "count": len(arr),
                "mean_ms": round(arr.mean(), 2),
                "std_ms": round(arr.std(), 2),
                "p95_ms": round(np.percentile(arr, 95), 2),
                "min_ms": round(arr.min(), 2),
                "max_ms": round(arr.max(), 2),
            }
        return stats


class NetworkPartitionError(Exception):
    """Raised when a node is partitioned and cannot communicate."""
    pass
