"""
Provenance Tracker — Artifact Lifecycle Recording.

Records every state transition of a model artifact as a hash-chained
provenance event. Ensures immutable audit trail for Zero-Trust verification.
"""

import hashlib
import json
import os
import time
from datetime import datetime
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field, asdict


@dataclass
class ProvenanceEvent:
    """A single event in an artifact's provenance chain."""
    event_id: str
    artifact_id: str
    event_type: str  # created, signed, validated, aggregated, deployed
    actor_id: str  # Node ID or Agent ID
    actor_type: str  # node, agent
    timestamp: str = ""
    content_hash: str = ""
    previous_hash: str = ""  # Hash of previous event (chain link)
    event_hash: str = ""  # Hash of this event
    metadata: Dict[str, Any] = field(default_factory=dict)
    signature: str = ""  # HMAC signature of event
    
    def __post_init__(self):
        if not self.timestamp:
            self.timestamp = datetime.utcnow().isoformat()
        if not self.event_hash:
            self.event_hash = self._compute_hash()
    
    def _compute_hash(self) -> str:
        """Compute SHA-256 hash of event content."""
        data = {
            "event_id": self.event_id,
            "artifact_id": self.artifact_id,
            "event_type": self.event_type,
            "actor_id": self.actor_id,
            "content_hash": self.content_hash,
            "previous_hash": self.previous_hash,
            "timestamp": self.timestamp,
        }
        return hashlib.sha256(
            json.dumps(data, sort_keys=True).encode()
        ).hexdigest()


class ProvenanceTracker:
    """
    Tracks artifact provenance as a hash-chained event log.
    
    Each artifact has an ordered list of events forming an immutable chain.
    Breaking any link invalidates the entire chain — detected by chain_validator.
    """
    
    def __init__(self, storage_dir: str = "traceability/data"):
        self.storage_dir = storage_dir
        self.chains: Dict[str, List[ProvenanceEvent]] = {}
        self.event_counter = 0
        os.makedirs(storage_dir, exist_ok=True)
    
    def record_creation(
        self,
        artifact_id: str,
        creator_id: str,
        creator_type: str,
        content_hash: str,
        metadata: Optional[dict] = None
    ) -> ProvenanceEvent:
        """Record artifact creation (genesis event)."""
        event = ProvenanceEvent(
            event_id=self._next_event_id(),
            artifact_id=artifact_id,
            event_type="created",
            actor_id=creator_id,
            actor_type=creator_type,
            content_hash=content_hash,
            previous_hash="0" * 64,  # Genesis — no previous
            metadata=metadata or {}
        )
        
        self.chains[artifact_id] = [event]
        self._persist_event(event)
        return event
    
    def record_event(
        self,
        artifact_id: str,
        event_type: str,
        actor_id: str,
        actor_type: str,
        content_hash: str,
        metadata: Optional[dict] = None
    ) -> ProvenanceEvent:
        """Record a subsequent event in the artifact's provenance chain.
        Auto-creates a genesis entry if the chain does not yet exist."""
        if artifact_id not in self.chains:
            # Auto-genesis for agent-mediated events
            self.record_creation(
                artifact_id=artifact_id,
                creator_id=actor_id,
                creator_type=actor_type,
                content_hash=content_hash,
                metadata={"auto_genesis": True},
            )
        
        chain = self.chains[artifact_id]
        previous_hash = chain[-1].event_hash
        
        event = ProvenanceEvent(
            event_id=self._next_event_id(),
            artifact_id=artifact_id,
            event_type=event_type,
            actor_id=actor_id,
            actor_type=actor_type,
            content_hash=content_hash,
            previous_hash=previous_hash,
            metadata=metadata or {}
        )
        
        chain.append(event)
        self._persist_event(event)
        return event
    
    def record_signing(
        self, artifact_id: str, signer_id: str, content_hash: str,
        signature: str
    ) -> ProvenanceEvent:
        """Record artifact signing event."""
        return self.record_event(
            artifact_id=artifact_id,
            event_type="signed",
            actor_id=signer_id,
            actor_type="agent",
            content_hash=content_hash,
            metadata={"signature": signature}
        )
    
    def record_validation(
        self, artifact_id: str, validator_id: str, content_hash: str,
        gates_passed: list, gates_failed: list
    ) -> ProvenanceEvent:
        """Record validation pipeline result."""
        return self.record_event(
            artifact_id=artifact_id,
            event_type="validated",
            actor_id=validator_id,
            actor_type="agent",
            content_hash=content_hash,
            metadata={
                "gates_passed": gates_passed,
                "gates_failed": gates_failed,
                "all_passed": len(gates_failed) == 0
            }
        )
    
    def record_aggregation(
        self, artifact_id: str, orchestrator_id: str,
        content_hash: str, source_artifacts: list,
        aggregation_method: str
    ) -> ProvenanceEvent:
        """Record aggregation event (multiple artifacts → one)."""
        return self.record_event(
            artifact_id=artifact_id,
            event_type="aggregated",
            actor_id=orchestrator_id,
            actor_type="agent",
            content_hash=content_hash,
            metadata={
                "source_artifacts": source_artifacts,
                "aggregation_method": aggregation_method
            }
        )
    
    def record_deployment(
        self, artifact_id: str, deployer_id: str, content_hash: str,
        deployment_target: str
    ) -> ProvenanceEvent:
        """Record model deployment event."""
        return self.record_event(
            artifact_id=artifact_id,
            event_type="deployed",
            actor_id=deployer_id,
            actor_type="agent",
            content_hash=content_hash,
            metadata={"target": deployment_target}
        )
    
    def get_chain(self, artifact_id: str) -> List[ProvenanceEvent]:
        """Get the full provenance chain for an artifact."""
        return self.chains.get(artifact_id, [])
    
    def get_chain_summary(self, artifact_id: str) -> dict:
        """Get a human-readable summary of the provenance chain."""
        chain = self.get_chain(artifact_id)
        if not chain:
            return {"error": f"No chain found for {artifact_id}"}
        
        return {
            "artifact_id": artifact_id,
            "chain_length": len(chain),
            "created_by": chain[0].actor_id,
            "created_at": chain[0].timestamp,
            "latest_event": chain[-1].event_type,
            "latest_actor": chain[-1].actor_id,
            "latest_at": chain[-1].timestamp,
            "events": [
                {
                    "type": e.event_type,
                    "actor": e.actor_id,
                    "time": e.timestamp
                }
                for e in chain
            ]
        }
    
    def _next_event_id(self) -> str:
        self.event_counter += 1
        return f"evt-{self.event_counter:06d}"
    
    def _persist_event(self, event: ProvenanceEvent):
        """Append event to persistent JSONL storage."""
        path = os.path.join(self.storage_dir, f"{event.artifact_id}.jsonl")
        with open(path, "a") as f:
            f.write(json.dumps(asdict(event), default=str) + "\n")
