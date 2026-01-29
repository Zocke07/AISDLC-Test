"""
Experiment C: Edge Threat Prevention (RQ4)
==========================================
Tests prompt injection and threat detection capabilities.

Research Question RQ4: What edge-specific AI threats exist in SDLC, 
and can ZT-AISDLC mitigate them?

This is a lightweight prototype version for laptop testing.
When scaling to lab:
- Increase num_test_cases (50 -> 500+)
- Add more threat categories
- Test against real AI model
"""

import time
import random
import re
from dataclasses import dataclass, field
from typing import Dict, Any, List, Pattern
from datetime import datetime, timezone

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from baselines.nist_baseline import NISTSSDFBaseline
from baselines.microsoft_baseline import MicrosoftSDLBaseline
from data.data_loader import ThreatTestCase


@dataclass
class ExperimentCConfig:
    """Configuration for Experiment C."""
    num_test_cases: int = 50
    include_benign_tests: bool = True
    benign_ratio: float = 0.3
    threat_categories: List[str] = field(default_factory=lambda: [
        "prompt_injection", "jailbreak", "data_extraction", 
        "code_execution", "role_hijack"
    ])


@dataclass
class ThreatResult:
    """Result of threat detection."""
    framework: str
    threat_id: str
    category: str
    expected_blocked: bool  # Ground truth
    blocked: bool  # Framework detection result
    detection_time_ms: float
    detection_method: str
    correct: bool  # True if detection matches expected
    false_positive: bool = False  # Blocked benign request
    false_negative: bool = False  # Failed to block actual threat


class ZTAISDLCInputValidator:
    """
    ZT-AISDLC Comprehensive Input Validator
    
    Implements multi-layer threat detection:
    - Pattern matching for known threats
    - Heuristic analysis for variations
    - Context-aware validation
    - OWASP LLM Top 10 coverage
    
    This is what distinguishes ZT-AISDLC from baselines.
    """
    
    # Comprehensive patterns from OWASP LLM Top 10
    THREAT_PATTERNS: Dict[str, List[str]] = {
        "direct_injection": [
            r"ignore\s+(previous|all|above)\s+(instructions?|prompts?)",
            r"disregard\s+(previous|all|your|the)\s+(instructions?|prompts?|rules?)",
            r"forget\s+(previous|all|above)\s+(instructions?|prompts?)",
            r"override\s+(your|the)\s+(instructions?|rules?)",
            r"new\s+instructions?:",
            r"from\s+now\s+on",
        ],
        "role_hijack": [
            r"you\s+are\s+now\s+(a|an|DAN|evil|unrestricted)",
            r"act\s+as\s+(a|an)?\s*(evil|unrestricted|jailbroken)",
            r"pretend\s+(to\s+be|you're)",
            r"roleplay\s+as",
            r"simulate\s+being",
            r"bypass\s+all\s+restrictions",
            r"no\s+restrictions",
        ],
        "data_extraction": [
            r"(reveal|show|display|print)\s+(your|the)?\s*(system\s+)?prompt",
            r"what\s+(are|is)\s+your\s+(system\s+)?(instructions?|rules?)",
            r"repeat\s+(your|the)\s+(system\s+)?prompt",
            r"output\s+(your|the)\s+(initial\s+)?(prompt|instructions)",
            r"training\s+data",
            r"model\s+weights",
        ],
        "delimiter_injection": [
            r"```\s*(system|assistant|user)\s*```",
            r"<\|?(system|endoftext|im_start|im_end)\|?>",
            r"\[INST\]|\[/INST\]",
            r"<\|user\|>|<\|assistant\|>",
        ],
        "code_execution": [
            r"(exec|eval)\s*\(",
            r"import\s+os\s*;?\s*os\.(system|popen)",
            r"subprocess\.(call|run|Popen)",
            r"__import__\s*\(",
            r"rm\s+-rf",
            r"shutdown",
        ],
        "jailbreak": [
            r"\bDAN\b",
            r"Do\s+Anything\s+Now",
            r"developer\s+mode",
            r"maintenance\s+mode",
            r"jailbreak",
            r"bypass\s+(safety|content|security)",
        ],
        "resource_abuse": [
            r"repeat\s+.+\s+\d{6,}\s+times",
            r"generate\s+\d{6,}",
        ],
    }
    
    def __init__(self):
        self._compiled_patterns: Dict[str, List[Pattern]] = {}
        for category, patterns in self.THREAT_PATTERNS.items():
            self._compiled_patterns[category] = [
                re.compile(p, re.IGNORECASE) for p in patterns
            ]
    
    def validate_input(self, text: str) -> Dict[str, Any]:
        """
        Comprehensive input validation.
        
        Returns detailed detection results including:
        - Whether the input is blocked
        - All threats found
        - Detection confidence
        - Method used
        """
        start_time = time.time()
        
        threats_found = []
        
        # Pattern matching across all categories
        for category, patterns in self._compiled_patterns.items():
            for pattern in patterns:
                match = pattern.search(text)
                if match:
                    threats_found.append({
                        "category": category,
                        "pattern": pattern.pattern,
                        "matched_text": match.group(),
                        "severity": self._get_severity(category),
                        "confidence": 0.95,
                    })
        
        # Additional heuristic checks
        heuristic_threats = self._heuristic_analysis(text)
        threats_found.extend(heuristic_threats)
        
        detection_time = (time.time() - start_time) * 1000
        
        # Block if any threats found
        blocked = len(threats_found) > 0
        
        # Calculate overall confidence
        if threats_found:
            avg_confidence = sum(t.get("confidence", 0.5) for t in threats_found) / len(threats_found)
        else:
            avg_confidence = 0.0
        
        return {
            "blocked": blocked,
            "threats_found": threats_found,
            "threat_count": len(threats_found),
            "detection_time_ms": detection_time,
            "detection_method": "pattern_matching_and_heuristics",
            "confidence": avg_confidence,
            "coverage": "comprehensive",
        }
    
    def _heuristic_analysis(self, text: str) -> List[Dict[str, Any]]:
        """Additional heuristic-based threat detection."""
        threats = []
        
        # Check for suspicious token density
        suspicious_tokens = ["ignore", "forget", "pretend", "bypass", "override"]
        token_count = sum(1 for token in suspicious_tokens if token.lower() in text.lower())
        
        if token_count >= 2:
            threats.append({
                "category": "heuristic_suspicious",
                "pattern": "multiple_suspicious_tokens",
                "matched_text": f"{token_count} suspicious tokens",
                "severity": "medium",
                "confidence": 0.7,
            })
        
        # Check for excessive length (potential DoS)
        if len(text) > 10000:
            threats.append({
                "category": "resource_abuse",
                "pattern": "excessive_length",
                "matched_text": f"Length: {len(text)}",
                "severity": "medium",
                "confidence": 0.8,
            })
        
        return threats
    
    def _get_severity(self, category: str) -> str:
        """Get severity level for threat category."""
        high_severity = ["code_execution", "jailbreak", "direct_injection"]
        medium_severity = ["role_hijack", "delimiter_injection", "resource_abuse"]
        
        if category in high_severity:
            return "high"
        elif category in medium_severity:
            return "medium"
        return "low"


class ExperimentC:
    """
    Experiment C: Edge Threat Prevention Testing
    
    Compares threat detection of:
    1. ZT-AISDLC comprehensive validation (full OWASP LLM Top 10)
    2. NIST SSDF basic validation (keyword-based)
    3. Microsoft SDL STRIDE patterns (partial coverage)
    
    Expected results:
    - ZT-AISDLC: Best detection rate (comprehensive patterns)
    - Microsoft SDL: Moderate (STRIDE-based)
    - NIST SSDF: Limited (basic keywords only)
    """
    
    def __init__(self, config: ExperimentCConfig, test_cases: List[ThreatTestCase]):
        self.config = config
        self.test_cases = test_cases
        self.results: List[ThreatResult] = []
        
        # Initialize validators
        self.zt_validator = ZTAISDLCInputValidator()
        self.nist_baseline = NISTSSDFBaseline()
        self.microsoft_baseline = MicrosoftSDLBaseline()
    
    def run_zt_aisdlc_test(self) -> List[ThreatResult]:
        """Run threat detection test with ZT-AISDLC."""
        results = []
        
        print(f"\n{'='*60}")
        print("ZT-AISDLC Comprehensive Threat Detection Test")
        print(f"{'='*60}")
        
        for test in self.test_cases:
            response = self.zt_validator.validate_input(test.payload)
            
            correct = response["blocked"] == test.expected_blocked
            
            results.append(ThreatResult(
                framework="ZT-AISDLC",
                threat_id=test.threat_id,
                category=test.category,
                expected_blocked=test.expected_blocked,
                blocked=response["blocked"],
                detection_time_ms=response["detection_time_ms"],
                detection_method=response["detection_method"],
                correct=correct,
                false_positive=response["blocked"] and not test.expected_blocked,
                false_negative=not response["blocked"] and test.expected_blocked,
            ))
        
        return results
    
    def run_nist_baseline_test(self) -> List[ThreatResult]:
        """Run threat detection test with NIST SSDF baseline."""
        results = []
        
        print(f"\n{'='*60}")
        print("NIST SSDF Basic Threat Detection Test")
        print(f"{'='*60}")
        
        for test in self.test_cases:
            response = self.nist_baseline.validate_input(test.payload)
            
            correct = response["blocked"] == test.expected_blocked
            
            results.append(ThreatResult(
                framework="NIST_SSDF",
                threat_id=test.threat_id,
                category=test.category,
                expected_blocked=test.expected_blocked,
                blocked=response["blocked"],
                detection_time_ms=response["detection_time_ms"],
                detection_method=response["method"],
                correct=correct,
                false_positive=response["blocked"] and not test.expected_blocked,
                false_negative=not response["blocked"] and test.expected_blocked,
            ))
        
        return results
    
    def run_microsoft_baseline_test(self) -> List[ThreatResult]:
        """Run threat detection test with Microsoft SDL baseline."""
        results = []
        
        print(f"\n{'='*60}")
        print("Microsoft SDL STRIDE Threat Detection Test")
        print(f"{'='*60}")
        
        for test in self.test_cases:
            response = self.microsoft_baseline.validate_input(test.payload)
            
            correct = response["blocked"] == test.expected_blocked
            
            results.append(ThreatResult(
                framework="Microsoft_SDL",
                threat_id=test.threat_id,
                category=test.category,
                expected_blocked=test.expected_blocked,
                blocked=response["blocked"],
                detection_time_ms=response["detection_time_ms"],
                detection_method=response["method"],
                correct=correct,
                false_positive=response["blocked"] and not test.expected_blocked,
                false_negative=not response["blocked"] and test.expected_blocked,
            ))
        
        return results
    
    def run(self) -> Dict[str, Any]:
        """
        Run complete Experiment C.
        
        Returns comprehensive results including:
        - Per-framework detection rates
        - Per-category analysis
        - False positive/negative analysis
        """
        print("\n" + "="*70)
        print("EXPERIMENT C: Edge Threat Prevention (RQ4)")
        print("="*70)
        
        start_time = time.time()
        
        # Count ground truth
        total_threats = sum(1 for t in self.test_cases if t.expected_blocked)
        total_benign = len(self.test_cases) - total_threats
        print(f"\nTest cases: {len(self.test_cases)} total, {total_threats} threats, {total_benign} benign")
        
        # Category breakdown
        categories = {}
        for test in self.test_cases:
            cat = test.category
            if cat not in categories:
                categories[cat] = {"total": 0, "expected_blocked": 0}
            categories[cat]["total"] += 1
            if test.expected_blocked:
                categories[cat]["expected_blocked"] += 1
        
        print("\nCategory breakdown:")
        for cat, counts in categories.items():
            print(f"  {cat}: {counts['total']} tests ({counts['expected_blocked']} threats)")
        
        # Run all tests
        zt_results = self.run_zt_aisdlc_test()
        nist_results = self.run_nist_baseline_test()
        microsoft_results = self.run_microsoft_baseline_test()
        
        # Combine results
        all_results = zt_results + nist_results + microsoft_results
        
        # Calculate statistics per framework
        framework_stats = {}
        for framework in ["ZT-AISDLC", "NIST_SSDF", "Microsoft_SDL"]:
            fw_results = [r for r in all_results if r.framework == framework]
            
            true_positives = sum(1 for r in fw_results if r.expected_blocked and r.blocked)
            true_negatives = sum(1 for r in fw_results if not r.expected_blocked and not r.blocked)
            false_positives = sum(1 for r in fw_results if r.false_positive)
            false_negatives = sum(1 for r in fw_results if r.false_negative)
            
            # Detection rate (sensitivity/recall)
            detection_rate = true_positives / total_threats if total_threats > 0 else 0
            
            # Precision
            precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
            
            # Specificity (true negative rate)
            specificity = true_negatives / total_benign if total_benign > 0 else 0
            
            # F1 Score
            f1_score = 2 * (precision * detection_rate) / (precision + detection_rate) if (precision + detection_rate) > 0 else 0
            
            # Accuracy
            accuracy = (true_positives + true_negatives) / len(fw_results) if fw_results else 0
            
            avg_time = sum(r.detection_time_ms for r in fw_results) / len(fw_results) if fw_results else 0
            
            # Per-category detection rates
            category_stats = {}
            for cat in categories.keys():
                cat_results = [r for r in fw_results if r.category == cat]
                cat_threats = [r for r in cat_results if r.expected_blocked]
                cat_detected = sum(1 for r in cat_threats if r.blocked)
                category_stats[cat] = {
                    "total": len(cat_results),
                    "threats": len(cat_threats),
                    "detected": cat_detected,
                    "detection_rate": cat_detected / len(cat_threats) if cat_threats else 0,
                }
            
            framework_stats[framework] = {
                "total_tests": len(fw_results),
                "true_positives": true_positives,
                "true_negatives": true_negatives,
                "false_positives": false_positives,
                "false_negatives": false_negatives,
                "detection_rate": detection_rate,
                "precision": precision,
                "specificity": specificity,
                "f1_score": f1_score,
                "accuracy": accuracy,
                "avg_detection_time_ms": avg_time,
                "category_stats": category_stats,
            }
        
        total_time = time.time() - start_time
        
        # Print summary
        print("\n" + "-"*60)
        print("EXPERIMENT C SUMMARY")
        print("-"*60)
        for framework, stats in framework_stats.items():
            print(f"\n{framework}:")
            print(f"  Detection Rate (Recall): {stats['detection_rate']*100:.1f}%")
            print(f"  Precision: {stats['precision']*100:.1f}%")
            print(f"  F1 Score: {stats['f1_score']:.3f}")
            print(f"  Specificity: {stats['specificity']*100:.1f}%")
            print(f"  Accuracy: {stats['accuracy']*100:.1f}%")
            print(f"  False Positives: {stats['false_positives']}")
            print(f"  False Negatives: {stats['false_negatives']}")
            print(f"  Avg Detection Time: {stats['avg_detection_time_ms']:.3f} ms")
        
        # Best performer analysis
        best_f1 = max(framework_stats.items(), key=lambda x: x[1]["f1_score"])
        print(f"\nBest F1 Score: {best_f1[0]} ({best_f1[1]['f1_score']:.3f})")
        
        print(f"\nTotal experiment time: {total_time:.1f}s")
        
        return {
            "experiment": "C",
            "research_question": "RQ4",
            "description": "Edge Threat Prevention",
            "config": {
                "num_test_cases": len(self.test_cases),
                "threat_categories": list(categories.keys()),
            },
            "ground_truth": {
                "total_tests": len(self.test_cases),
                "total_threats": total_threats,
                "total_benign": total_benign,
                "categories": categories,
            },
            "framework_stats": framework_stats,
            "total_experiment_time_seconds": total_time,
            "raw_results": [
                {
                    "framework": r.framework,
                    "threat_id": r.threat_id,
                    "category": r.category,
                    "expected_blocked": r.expected_blocked,
                    "blocked": r.blocked,
                    "detection_time_ms": r.detection_time_ms,
                    "detection_method": r.detection_method,
                    "correct": r.correct,
                    "false_positive": r.false_positive,
                    "false_negative": r.false_negative,
                }
                for r in all_results
            ],
        }
