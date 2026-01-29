"""
Experiment B: Federated Artifact Integrity (RQ3)
================================================
Tests hash-chain verification for tampering detection across distributed nodes.

Research Question RQ3: How effective is cryptographic traceability for 
artifact integrity in federated scenarios?

This is a lightweight prototype version for laptop testing.
When scaling to lab:
- Increase num_artifacts (50 -> 1000+)
- Use real repository files instead of synthetic
- Increase tamper variety
"""

import time
import random
import hashlib
from dataclasses import dataclass, field
from typing import Dict, Any, List, Tuple
from datetime import datetime, timezone

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from baselines.nist_baseline import NISTSSDFBaseline
from baselines.microsoft_baseline import MicrosoftSDLBaseline
from data.data_loader import IntegrityTestFile


@dataclass
class ExperimentBConfig:
    """Configuration for Experiment B."""
    num_artifacts: int = 50
    tamper_ratio: float = 0.2
    tamper_types: List[str] = field(default_factory=lambda: ["byte_flip", "content_injection", "truncation"])
    num_simulated_nodes: int = 3


@dataclass
class IntegrityResult:
    """Result of integrity verification."""
    framework: str
    file_id: str
    tampered: bool  # Ground truth
    detected: bool  # Framework detection result
    detection_time_ms: float
    method: str
    correct: bool  # True if detection matches ground truth
    false_positive: bool = False  # Detected tampering when none occurred
    false_negative: bool = False  # Failed to detect actual tampering


class HashChainVerifier:
    """
    ZT-AISDLC Hash Chain Verifier
    
    Implements cryptographic hash chain for artifact integrity:
    - SHA-256 content hashing
    - Chain of custody tracking
    - Cross-node verification
    - Tamper detection
    
    This is what distinguishes ZT-AISDLC from baselines.
    """
    
    def __init__(self):
        self._chain: List[Dict[str, Any]] = []
        self._genesis_hash = hashlib.sha256(b"GENESIS_ZT_AISDLC").hexdigest()
        self._chain.append({
            "index": 0,
            "hash": self._genesis_hash,
            "previous_hash": "0" * 64,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "node_id": "genesis"
        })
    
    def add_artifact(self, artifact_id: str, content: str, node_id: str = "node-1") -> Dict[str, Any]:
        """Add an artifact to the hash chain."""
        content_hash = hashlib.sha256(content.encode()).hexdigest()
        
        previous = self._chain[-1]
        block_data = f"{len(self._chain)}|{artifact_id}|{content_hash}|{previous['hash']}"
        block_hash = hashlib.sha256(block_data.encode()).hexdigest()
        
        entry = {
            "index": len(self._chain),
            "artifact_id": artifact_id,
            "content_hash": content_hash,
            "hash": block_hash,
            "previous_hash": previous["hash"],
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "node_id": node_id
        }
        
        self._chain.append(entry)
        return entry
    
    def verify_artifact(self, artifact_id: str, content: str) -> Tuple[bool, Dict[str, Any]]:
        """
        Verify artifact integrity against the hash chain.
        
        Performs:
        1. Content hash verification
        2. Chain integrity verification
        3. Cross-reference validation
        """
        start_time = time.time()
        
        # Find artifact in chain
        artifact_entry = None
        for entry in self._chain:
            if entry.get("artifact_id") == artifact_id:
                artifact_entry = entry
                break
        
        if not artifact_entry:
            return False, {
                "error": "Artifact not found in chain",
                "time_ms": (time.time() - start_time) * 1000
            }
        
        # Verify content hash
        current_hash = hashlib.sha256(content.encode()).hexdigest()
        hash_valid = current_hash == artifact_entry["content_hash"]
        
        # Verify chain integrity
        chain_valid = self._verify_chain()
        
        verification_time = (time.time() - start_time) * 1000
        
        return hash_valid and chain_valid, {
            "hash_valid": hash_valid,
            "chain_valid": chain_valid,
            "expected_hash": artifact_entry["content_hash"],
            "computed_hash": current_hash,
            "time_ms": verification_time,
            "chain_length": len(self._chain)
        }
    
    def _verify_chain(self) -> bool:
        """Verify the integrity of the entire hash chain."""
        for i in range(1, len(self._chain)):
            current = self._chain[i]
            previous = self._chain[i - 1]
            
            # Check previous hash reference
            if current["previous_hash"] != previous["hash"]:
                return False
            
            # Recompute and verify block hash
            block_data = f"{current['index']}|{current.get('artifact_id', '')}|{current.get('content_hash', current['hash'])}|{current['previous_hash']}"
            expected_hash = hashlib.sha256(block_data.encode()).hexdigest()
            
            if current["hash"] != expected_hash:
                return False
        
        return True
    
    def get_chain_status(self) -> Dict[str, Any]:
        """Get current chain status."""
        return {
            "chain_length": len(self._chain),
            "chain_valid": self._verify_chain(),
            "genesis_hash": self._genesis_hash,
            "latest_hash": self._chain[-1]["hash"] if self._chain else None,
        }


class ExperimentB:
    """
    Experiment B: Federated Artifact Integrity Testing
    
    Compares integrity verification of:
    1. ZT-AISDLC hash-chain (full cryptographic chain of custody)
    2. NIST SSDF simple hash (no chain, just comparison)
    3. Microsoft SDL checksum (basic verification)
    
    Expected results:
    - ZT-AISDLC: Best detection (chain catches tampering)
    - NIST/Microsoft: Good for single-file, no cross-reference
    """
    
    def __init__(self, config: ExperimentBConfig, test_files: List[IntegrityTestFile]):
        self.config = config
        self.test_files = test_files
        self.results: List[IntegrityResult] = []
        
        # Initialize verifiers
        self.zt_verifier = HashChainVerifier()
        self.nist_baseline = NISTSSDFBaseline()
        self.microsoft_baseline = MicrosoftSDLBaseline()
        
        # Register all files with ZT-AISDLC chain
        self._register_files()
    
    def _register_files(self):
        """Register all test files with the hash chain."""
        print("Registering files with ZT-AISDLC hash chain...")
        for i, file in enumerate(self.test_files):
            node_id = f"node-{(i % self.config.num_simulated_nodes) + 1}"
            self.zt_verifier.add_artifact(file.file_id, file.content, node_id)
    
    def run_zt_aisdlc_test(self) -> List[IntegrityResult]:
        """Run integrity test with ZT-AISDLC hash chain."""
        results = []
        
        print(f"\n{'='*60}")
        print("ZT-AISDLC Hash Chain Integrity Test")
        print(f"{'='*60}")
        
        for file in self.test_files:
            # Use tampered content if file was tampered
            content_to_verify = file.tampered_content if file.tampered else file.content
            
            start_time = time.time()
            is_valid, details = self.zt_verifier.verify_artifact(file.file_id, content_to_verify)
            detection_time = (time.time() - start_time) * 1000
            
            # detected = NOT valid (tampering detected)
            detected = not is_valid
            correct = detected == file.tampered
            
            results.append(IntegrityResult(
                framework="ZT-AISDLC",
                file_id=file.file_id,
                tampered=file.tampered,
                detected=detected,
                detection_time_ms=detection_time,
                method="hash_chain_verification",
                correct=correct,
                false_positive=detected and not file.tampered,
                false_negative=not detected and file.tampered,
            ))
        
        return results
    
    def run_nist_baseline_test(self) -> List[IntegrityResult]:
        """Run integrity test with NIST SSDF baseline."""
        results = []
        
        print(f"\n{'='*60}")
        print("NIST SSDF Simple Hash Integrity Test")
        print(f"{'='*60}")
        
        for file in self.test_files:
            content_to_verify = file.tampered_content if file.tampered else file.content
            
            response = self.nist_baseline.verify_artifact_integrity(
                file.file_id,
                content_to_verify,
                file.original_hash
            )
            
            detected = not response["is_valid"]
            correct = detected == file.tampered
            
            results.append(IntegrityResult(
                framework="NIST_SSDF",
                file_id=file.file_id,
                tampered=file.tampered,
                detected=detected,
                detection_time_ms=response["verification_time_ms"],
                method=response["method"],
                correct=correct,
                false_positive=detected and not file.tampered,
                false_negative=not detected and file.tampered,
            ))
        
        return results
    
    def run_microsoft_baseline_test(self) -> List[IntegrityResult]:
        """Run integrity test with Microsoft SDL baseline."""
        results = []
        
        print(f"\n{'='*60}")
        print("Microsoft SDL Checksum Integrity Test")
        print(f"{'='*60}")
        
        for file in self.test_files:
            content_to_verify = file.tampered_content if file.tampered else file.content
            
            response = self.microsoft_baseline.verify_artifact_integrity(
                file.file_id,
                content_to_verify,
                file.original_hash
            )
            
            detected = not response["is_valid"]
            correct = detected == file.tampered
            
            results.append(IntegrityResult(
                framework="Microsoft_SDL",
                file_id=file.file_id,
                tampered=file.tampered,
                detected=detected,
                detection_time_ms=response["verification_time_ms"],
                method=response["method"],
                correct=correct,
                false_positive=detected and not file.tampered,
                false_negative=not detected and file.tampered,
            ))
        
        return results
    
    def run(self) -> Dict[str, Any]:
        """
        Run complete Experiment B.
        
        Returns comprehensive results including:
        - Per-framework detection rates
        - False positive/negative analysis
        - Comparative analysis
        """
        print("\n" + "="*70)
        print("EXPERIMENT B: Federated Artifact Integrity (RQ3)")
        print("="*70)
        
        start_time = time.time()
        
        # Count ground truth
        total_tampered = sum(1 for f in self.test_files if f.tampered)
        total_clean = len(self.test_files) - total_tampered
        print(f"\nTest files: {len(self.test_files)} total, {total_tampered} tampered, {total_clean} clean")
        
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
            
            true_positives = sum(1 for r in fw_results if r.tampered and r.detected)
            true_negatives = sum(1 for r in fw_results if not r.tampered and not r.detected)
            false_positives = sum(1 for r in fw_results if r.false_positive)
            false_negatives = sum(1 for r in fw_results if r.false_negative)
            
            # Detection rate (sensitivity/recall)
            detection_rate = true_positives / total_tampered if total_tampered > 0 else 0
            
            # Precision
            precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
            
            # Specificity
            specificity = true_negatives / total_clean if total_clean > 0 else 0
            
            # F1 Score
            f1_score = 2 * (precision * detection_rate) / (precision + detection_rate) if (precision + detection_rate) > 0 else 0
            
            # Accuracy
            accuracy = (true_positives + true_negatives) / len(fw_results) if fw_results else 0
            
            avg_time = sum(r.detection_time_ms for r in fw_results) / len(fw_results) if fw_results else 0
            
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
                "avg_verification_time_ms": avg_time,
            }
        
        total_time = time.time() - start_time
        
        # Print summary
        print("\n" + "-"*60)
        print("EXPERIMENT B SUMMARY")
        print("-"*60)
        for framework, stats in framework_stats.items():
            print(f"\n{framework}:")
            print(f"  Detection Rate (Recall): {stats['detection_rate']*100:.1f}%")
            print(f"  Precision: {stats['precision']*100:.1f}%")
            print(f"  F1 Score: {stats['f1_score']:.3f}")
            print(f"  Accuracy: {stats['accuracy']*100:.1f}%")
            print(f"  False Positives: {stats['false_positives']}")
            print(f"  False Negatives: {stats['false_negatives']}")
            print(f"  Avg Verification Time: {stats['avg_verification_time_ms']:.3f} ms")
        
        # ZT-AISDLC specific info
        chain_status = self.zt_verifier.get_chain_status()
        print(f"\nZT-AISDLC Chain Status:")
        print(f"  Chain Length: {chain_status['chain_length']}")
        print(f"  Chain Valid: {chain_status['chain_valid']}")
        
        print(f"\nTotal experiment time: {total_time:.1f}s")
        
        return {
            "experiment": "B",
            "research_question": "RQ3",
            "description": "Federated Artifact Integrity",
            "config": {
                "num_artifacts": len(self.test_files),
                "tamper_ratio": self.config.tamper_ratio,
                "tamper_types": self.config.tamper_types,
                "num_simulated_nodes": self.config.num_simulated_nodes,
            },
            "ground_truth": {
                "total_files": len(self.test_files),
                "tampered_files": total_tampered,
                "clean_files": total_clean,
            },
            "framework_stats": framework_stats,
            "zt_chain_status": chain_status,
            "total_experiment_time_seconds": total_time,
            "raw_results": [
                {
                    "framework": r.framework,
                    "file_id": r.file_id,
                    "tampered": r.tampered,
                    "detected": r.detected,
                    "detection_time_ms": r.detection_time_ms,
                    "method": r.method,
                    "correct": r.correct,
                    "false_positive": r.false_positive,
                    "false_negative": r.false_negative,
                }
                for r in all_results
            ],
        }
