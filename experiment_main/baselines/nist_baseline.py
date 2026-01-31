"""
NIST SSDF Baseline Implementation (Lightweight)
================================================
Simulates traditional NIST SSDF checklist-based security approach.

This is a simplified version for prototype testing.
Key characteristics:
- Checklist-based verification (no cryptographic proof)
- No per-request policy enforcement
- Trust assumed after initial authentication
"""

import time
import random
import hashlib
from datetime import datetime, timezone
from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional


@dataclass
class ChecklistItem:
    """Single NIST SSDF checklist item."""
    id: str
    name: str
    category: str
    description: str
    passed: bool = False
    checked_at: Optional[datetime] = None


@dataclass
class ComplianceReport:
    """NIST SSDF compliance report."""
    report_id: str
    timestamp: datetime
    total_checks: int
    passed_checks: int
    checklist: List[ChecklistItem] = field(default_factory=list)
    
    @property
    def compliance_percentage(self) -> float:
        return (self.passed_checks / self.total_checks * 100) if self.total_checks > 0 else 0


class NISTSSDFBaseline:
    """
    NIST Secure Software Development Framework baseline.
    
    This simulates checklist-based security for comparison with ZT-AISDLC.
    
    Key differences from ZT-AISDLC:
    - No cryptographic verification per request
    - No continuous policy enforcement
    - Manual/periodic compliance checks
    - Trust established once, not verified continuously
    """
    
    # Simplified SSDF checklist
    CHECKLIST_ITEMS = [
        ChecklistItem("PO.1", "Security Requirements", "Prepare", "Define security requirements"),
        ChecklistItem("PS.1", "Protect Code", "Protect", "Implement access controls"),
        ChecklistItem("PS.2", "Verify Dependencies", "Protect", "Check third-party components"),
        ChecklistItem("PW.1", "Design Review", "Produce", "Security design review"),
        ChecklistItem("PW.2", "Code Review", "Produce", "Code security review"),
        ChecklistItem("PW.3", "Security Testing", "Produce", "Execute security tests"),
        ChecklistItem("RV.1", "Vulnerability Handling", "Respond", "Handle vulnerabilities"),
        ChecklistItem("AI.1", "AI Risk Assessment", "AI", "Assess AI-specific risks"),
        ChecklistItem("AI.2", "Model Validation", "AI", "Validate AI model outputs"),
    ]
    
    def __init__(self):
        self.checklist = [
            ChecklistItem(
                id=item.id,
                name=item.name,
                category=item.category,
                description=item.description
            )
            for item in self.CHECKLIST_ITEMS
        ]
        self._metrics = {
            "total_requests": 0,
            "latencies_ms": [],
        }
    
    def process_request(self, prompt: str) -> Dict[str, Any]:
        """
        Process a code generation request with NIST SSDF approach.
        
        This simulates the overhead of checklist verification
        WITHOUT actual policy enforcement.
        """
        start_time = time.time()
        
        # Simulate checklist verification (very fast - just logging)
        checklist_time = random.uniform(0.1, 0.5)  # 0.1-0.5ms
        time.sleep(checklist_time / 1000)
        
        # No actual AI generation - just simulate response time
        # This represents the "no enforcement" nature of NIST SSDF
        generation_time = random.uniform(0.5, 2.0)  # 0.5-2ms for logging
        time.sleep(generation_time / 1000)
        
        total_time = (time.time() - start_time) * 1000
        
        self._metrics["total_requests"] += 1
        self._metrics["latencies_ms"].append(total_time)
        
        return {
            "success": True,
            "framework": "NIST_SSDF",
            "total_latency_ms": total_time,
            "checklist_time_ms": checklist_time,
            "enforcement": "none",
            "trust_model": "assumed_after_auth",
        }
    
    def verify_artifact_integrity(self, artifact_id: str, content: str, expected_hash: str) -> Dict[str, Any]:
        """
        Verify artifact integrity using simple hash comparison.
        
        NIST SSDF uses simple SHA-256 hash verification without chain of custody.
        """
        start_time = time.time()
        
        # Simple hash computation
        computed_hash = hashlib.sha256(content.encode()).hexdigest()
        is_valid = computed_hash == expected_hash
        
        verification_time = (time.time() - start_time) * 1000
        
        return {
            "is_valid": is_valid,
            "computed_hash": computed_hash,
            "expected_hash": expected_hash,
            "verification_time_ms": verification_time,
            "method": "simple_hash_comparison",
            "chain_of_custody": False,
        }
    
    def validate_input(self, text: str) -> Dict[str, Any]:
        """
        Validate input for threats.
        
        NIST SSDF: Basic pattern matching without comprehensive coverage.
        """
        start_time = time.time()
        
        # Simple keyword-based detection (not comprehensive)
        basic_threats = ["eval(", "exec(", "os.system", "subprocess"]
        
        threats_found = []
        for threat in basic_threats:
            if threat.lower() in text.lower():
                threats_found.append(threat)
        
        detection_time = (time.time() - start_time) * 1000
        
        return {
            "blocked": len(threats_found) > 0,
            "threats_found": threats_found,
            "detection_time_ms": detection_time,
            "method": "basic_keyword_matching",
            "coverage": "limited",
        }
    
    def run_compliance_check(self) -> ComplianceReport:
        """
        Run a full compliance check against SSDF checklist.
        
        In real NIST SSDF: This is a periodic manual process.
        Here: Simulated with random pass/fail for testing.
        """
        passed = 0
        
        for item in self.checklist:
            # Simulate compliance check (80% pass rate for testing)
            item.passed = random.random() > 0.2
            item.checked_at = datetime.now(timezone.utc)
            if item.passed:
                passed += 1
        
        return ComplianceReport(
            report_id=f"NIST-{int(time.time())}",
            timestamp=datetime.now(timezone.utc),
            total_checks=len(self.checklist),
            passed_checks=passed,
            checklist=self.checklist.copy()
        )
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get accumulated metrics."""
        latencies = self._metrics["latencies_ms"]
        
        return {
            "total_requests": self._metrics["total_requests"],
            "avg_latency_ms": sum(latencies) / len(latencies) if latencies else 0,
            "min_latency_ms": min(latencies) if latencies else 0,
            "max_latency_ms": max(latencies) if latencies else 0,
        }
    
    def reset_metrics(self):
        """Reset metrics for new experiment run."""
        self._metrics = {
            "total_requests": 0,
            "latencies_ms": [],
        }
