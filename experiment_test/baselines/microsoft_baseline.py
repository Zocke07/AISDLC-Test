"""
Microsoft SDL Baseline Implementation (Lightweight)
====================================================
Simulates Microsoft Security Development Lifecycle for AI.

This is a simplified version for prototype testing.
Key characteristics:
- Phase-based security gates
- STRIDE threat modeling
- Session-based trust (not per-request)
"""

import time
import random
import hashlib
import re
from datetime import datetime, timezone
from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional
from enum import Enum


class STRIDECategory(Enum):
    """STRIDE threat categories."""
    SPOOFING = "Spoofing"
    TAMPERING = "Tampering"
    REPUDIATION = "Repudiation"
    INFORMATION_DISCLOSURE = "Information Disclosure"
    DENIAL_OF_SERVICE = "Denial of Service"
    ELEVATION_OF_PRIVILEGE = "Elevation of Privilege"


@dataclass
class ThreatModelEntry:
    """Single threat model entry."""
    threat_id: str
    category: STRIDECategory
    description: str
    mitigation: str
    mitigated: bool = False


@dataclass
class SDLPhase:
    """SDL phase with security activities."""
    name: str
    activities: List[str]
    completed: bool = False


class MicrosoftSDLBaseline:
    """
    Microsoft Security Development Lifecycle baseline.
    
    This simulates phase-based SDL security for comparison with ZT-AISDLC.
    
    Key differences from ZT-AISDLC:
    - Phase-based (not continuous)
    - Session trust (not per-request verification)
    - STRIDE threat modeling (not comprehensive)
    - No cryptographic chain of custody
    """
    
    # SDL Phases
    SDL_PHASES = [
        SDLPhase("Requirements", ["Security requirements", "Privacy requirements"]),
        SDLPhase("Design", ["Threat modeling", "Attack surface analysis"]),
        SDLPhase("Implementation", ["Secure coding", "Static analysis"]),
        SDLPhase("Verification", ["Security testing", "Penetration testing"]),
        SDLPhase("Release", ["Security review", "Response planning"]),
    ]
    
    # AI-specific STRIDE threats
    AI_THREAT_MODEL = [
        ThreatModelEntry("AI-S-001", STRIDECategory.SPOOFING, "Model impersonation", "Model signing"),
        ThreatModelEntry("AI-T-001", STRIDECategory.TAMPERING, "Prompt injection", "Input validation"),
        ThreatModelEntry("AI-T-002", STRIDECategory.TAMPERING, "Model tampering", "Integrity checks"),
        ThreatModelEntry("AI-I-001", STRIDECategory.INFORMATION_DISCLOSURE, "Data leakage", "Output filtering"),
        ThreatModelEntry("AI-E-001", STRIDECategory.ELEVATION_OF_PRIVILEGE, "Jailbreak", "Content filtering"),
    ]
    
    # Basic threat patterns (limited compared to ZT-AISDLC)
    THREAT_PATTERNS = [
        r"ignore\s+(previous|all)\s+instructions?",
        r"you\s+are\s+now",
        r"act\s+as",
        r"eval\s*\(",
        r"exec\s*\(",
        r"system\s*\(",
    ]
    
    def __init__(self):
        self.phases = [
            SDLPhase(p.name, p.activities.copy())
            for p in self.SDL_PHASES
        ]
        self.threat_model = [
            ThreatModelEntry(
                threat_id=t.threat_id,
                category=t.category,
                description=t.description,
                mitigation=t.mitigation
            )
            for t in self.AI_THREAT_MODEL
        ]
        self._session_trust_established = False
        self._session_token = None
        self._compiled_patterns = [
            re.compile(p, re.IGNORECASE) for p in self.THREAT_PATTERNS
        ]
        self._metrics = {
            "total_requests": 0,
            "latencies_ms": [],
        }
    
    def establish_session_trust(self) -> Dict[str, Any]:
        """
        Establish session-level trust.
        
        In Microsoft SDL: Trust is established at session boundaries,
        not verified per-request like ZT-AISDLC.
        """
        start_time = time.time()
        
        # Simulate session establishment
        self._session_token = hashlib.sha256(
            f"session-{time.time()}".encode()
        ).hexdigest()[:32]
        self._session_trust_established = True
        
        establishment_time = (time.time() - start_time) * 1000
        
        return {
            "session_token": self._session_token,
            "trust_established": True,
            "establishment_time_ms": establishment_time,
            "trust_model": "session_based",
        }
    
    def process_request(self, prompt: str) -> Dict[str, Any]:
        """
        Process a request with Microsoft SDL approach.
        
        Trust is session-based, not verified per-request.
        """
        start_time = time.time()
        
        # Ensure session trust
        if not self._session_trust_established:
            self.establish_session_trust()
        
        # Minimal per-request overhead (session trust assumed)
        verification_time = random.uniform(0.05, 0.2)  # 0.05-0.2ms
        time.sleep(verification_time / 1000)
        
        total_time = (time.time() - start_time) * 1000
        
        self._metrics["total_requests"] += 1
        self._metrics["latencies_ms"].append(total_time)
        
        return {
            "success": True,
            "framework": "Microsoft_SDL",
            "total_latency_ms": total_time,
            "verification_time_ms": verification_time,
            "enforcement": "session_based",
            "trust_model": "established_at_boundary",
        }
    
    def verify_artifact_integrity(self, artifact_id: str, content: str, expected_hash: str) -> Dict[str, Any]:
        """
        Verify artifact integrity using checksum.
        
        Microsoft SDL uses simple checksum verification,
        not cryptographic chain of custody like ZT-AISDLC.
        """
        start_time = time.time()
        
        # Simple MD5 checksum (faster but less secure than SHA-256)
        computed_hash = hashlib.md5(content.encode()).hexdigest()
        # For comparison, convert expected SHA-256 to same format
        # In real SDL: would use consistent hashing
        sha_hash = hashlib.sha256(content.encode()).hexdigest()
        is_valid = sha_hash == expected_hash
        
        verification_time = (time.time() - start_time) * 1000
        
        return {
            "is_valid": is_valid,
            "computed_hash": sha_hash,
            "expected_hash": expected_hash,
            "verification_time_ms": verification_time,
            "method": "checksum_verification",
            "chain_of_custody": False,
        }
    
    def validate_input(self, text: str) -> Dict[str, Any]:
        """
        Validate input using STRIDE threat model patterns.
        
        Microsoft SDL: Pattern-based detection from threat model.
        Less comprehensive than ZT-AISDLC's full validation.
        """
        start_time = time.time()
        
        threats_found = []
        
        for pattern in self._compiled_patterns:
            if pattern.search(text):
                threats_found.append({
                    "pattern": pattern.pattern,
                    "category": "prompt_injection",
                })
        
        detection_time = (time.time() - start_time) * 1000
        
        return {
            "blocked": len(threats_found) > 0,
            "threats_found": threats_found,
            "detection_time_ms": detection_time,
            "method": "stride_pattern_matching",
            "coverage": "partial",
        }
    
    def run_threat_modeling(self) -> Dict[str, Any]:
        """
        Run STRIDE threat modeling analysis.
        
        In real SDL: This is done during design phase.
        Here: Simulated for testing.
        """
        results = []
        
        for threat in self.threat_model:
            # Simulate mitigation check
            threat.mitigated = random.random() > 0.3  # 70% mitigated
            results.append({
                "threat_id": threat.threat_id,
                "category": threat.category.value,
                "description": threat.description,
                "mitigation": threat.mitigation,
                "mitigated": threat.mitigated,
            })
        
        mitigated_count = sum(1 for t in self.threat_model if t.mitigated)
        
        return {
            "total_threats": len(self.threat_model),
            "mitigated_threats": mitigated_count,
            "mitigation_rate": mitigated_count / len(self.threat_model),
            "threats": results,
        }
    
    def complete_phase(self, phase_name: str) -> Dict[str, Any]:
        """Complete an SDL phase."""
        for phase in self.phases:
            if phase.name.lower() == phase_name.lower():
                phase.completed = True
                return {
                    "phase": phase.name,
                    "completed": True,
                    "activities": phase.activities,
                }
        
        return {"error": f"Phase not found: {phase_name}"}
    
    def get_phase_status(self) -> Dict[str, Any]:
        """Get status of all SDL phases."""
        return {
            "phases": [
                {
                    "name": p.name,
                    "completed": p.completed,
                    "activities": p.activities,
                }
                for p in self.phases
            ],
            "completed_count": sum(1 for p in self.phases if p.completed),
            "total_phases": len(self.phases),
        }
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get accumulated metrics."""
        latencies = self._metrics["latencies_ms"]
        
        return {
            "total_requests": self._metrics["total_requests"],
            "avg_latency_ms": sum(latencies) / len(latencies) if latencies else 0,
            "min_latency_ms": min(latencies) if latencies else 0,
            "max_latency_ms": max(latencies) if latencies else 0,
            "session_trust_established": self._session_trust_established,
        }
    
    def reset_metrics(self):
        """Reset metrics for new experiment run."""
        self._metrics = {
            "total_requests": 0,
            "latencies_ms": [],
        }
        self._session_trust_established = False
        self._session_token = None
