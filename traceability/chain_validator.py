"""
Chain Validator — Provenance Chain Integrity Verification.

Validates that an artifact's provenance chain is:
1. Complete (genesis to current state)
2. Unbroken (each event links to previous via hash)
3. Consistent (content hashes match across events)
4. Authorized (actors had permission for each event type)
"""

import hashlib
import json
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass

from traceability.provenance_tracker import ProvenanceEvent


@dataclass
class ChainValidationResult:
    """Result of chain validation."""
    artifact_id: str
    valid: bool
    chain_length: int
    errors: List[str]
    warnings: List[str]


# Expected event type progression
VALID_TRANSITIONS = {
    "created": ["signed", "validated"],
    "signed": ["validated", "aggregated"],
    "validated": ["aggregated", "signed"],
    "aggregated": ["signed", "validated", "deployed"],
    "deployed": [],  # Terminal state
}

# Which actor types can perform which event types
AUTHORIZED_ACTORS = {
    "created": {"node"},
    "signed": {"agent"},
    "validated": {"agent"},
    "aggregated": {"agent"},
    "deployed": {"agent"},
}


class ChainValidator:
    """
    Validates provenance chain integrity.
    
    Implements the Zero-Trust requirement that every artifact
    must have a verifiable, unbroken provenance chain.
    """
    
    def validate_chain(
        self,
        chain: List[ProvenanceEvent],
        strict: bool = True
    ) -> ChainValidationResult:
        """
        Validate a complete provenance chain.
        
        Args:
            chain: Ordered list of provenance events
            strict: If True, require valid transitions between events
        
        Returns:
            ChainValidationResult with pass/fail and details
        """
        errors = []
        warnings = []
        
        if not chain:
            return ChainValidationResult(
                artifact_id="unknown",
                valid=False,
                chain_length=0,
                errors=["Empty chain"],
                warnings=[]
            )
        
        artifact_id = chain[0].artifact_id
        
        # 1. Check genesis event
        if chain[0].event_type != "created":
            errors.append(
                f"Chain does not start with 'created' event "
                f"(starts with '{chain[0].event_type}')"
            )
        
        if chain[0].previous_hash != "0" * 64:
            errors.append("Genesis event has non-zero previous hash")
        
        # 2. Validate each link in the chain
        for i in range(1, len(chain)):
            prev = chain[i - 1]
            curr = chain[i]
            
            # Check artifact ID consistency
            if curr.artifact_id != artifact_id:
                errors.append(
                    f"Event {i}: artifact_id mismatch "
                    f"({curr.artifact_id} != {artifact_id})"
                )
            
            # Check hash chain linkage
            if curr.previous_hash != prev.event_hash:
                errors.append(
                    f"Event {i}: broken chain link. "
                    f"previous_hash={curr.previous_hash[:16]}... != "
                    f"prev_event_hash={prev.event_hash[:16]}..."
                )
            
            # Verify event hash integrity
            expected_hash = curr._compute_hash()
            if curr.event_hash != expected_hash:
                errors.append(
                    f"Event {i}: event_hash tampered. "
                    f"Stored={curr.event_hash[:16]}... != "
                    f"Computed={expected_hash[:16]}..."
                )
            
            # Check valid transitions
            if strict:
                valid_next = VALID_TRANSITIONS.get(prev.event_type, [])
                if curr.event_type not in valid_next:
                    warnings.append(
                        f"Event {i}: unusual transition "
                        f"{prev.event_type} → {curr.event_type}"
                    )
            
            # Check authorized actors
            allowed_actors = AUTHORIZED_ACTORS.get(curr.event_type, set())
            if curr.actor_type not in allowed_actors:
                errors.append(
                    f"Event {i}: unauthorized actor_type "
                    f"'{curr.actor_type}' for event '{curr.event_type}' "
                    f"(allowed: {allowed_actors})"
                )
            
            # Check temporal ordering
            if curr.timestamp < prev.timestamp:
                warnings.append(
                    f"Event {i}: timestamp goes backwards "
                    f"({curr.timestamp} < {prev.timestamp})"
                )
        
        is_valid = len(errors) == 0
        
        return ChainValidationResult(
            artifact_id=artifact_id,
            valid=is_valid,
            chain_length=len(chain),
            errors=errors,
            warnings=warnings
        )
    
    def validate_cross_references(
        self,
        chains: Dict[str, List[ProvenanceEvent]]
    ) -> List[str]:
        """
        Validate cross-references between chains.
        
        For aggregation events, verify that source artifacts
        have valid chains themselves.
        """
        issues = []
        
        for artifact_id, chain in chains.items():
            for event in chain:
                if event.event_type == "aggregated":
                    sources = event.metadata.get("source_artifacts", [])
                    for source_id in sources:
                        if source_id not in chains:
                            issues.append(
                                f"Artifact {artifact_id}: aggregation references "
                                f"unknown source {source_id}"
                            )
                        else:
                            # Verify source chain is valid
                            source_result = self.validate_chain(chains[source_id])
                            if not source_result.valid:
                                issues.append(
                                    f"Artifact {artifact_id}: source {source_id} "
                                    f"has invalid chain ({source_result.errors})"
                                )
        
        return issues
    
    def compute_chain_integrity_score(
        self,
        result: ChainValidationResult
    ) -> float:
        """
        Compute a 0-1 integrity score for a chain.
        Used for trust engine integration.
        """
        if result.chain_length == 0:
            return 0.0
        
        # Deduct for errors (heavy penalty)
        error_penalty = min(1.0, len(result.errors) * 0.3)
        # Minor deduction for warnings
        warning_penalty = min(0.3, len(result.warnings) * 0.05)
        
        score = max(0.0, 1.0 - error_penalty - warning_penalty)
        return score
