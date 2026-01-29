"""
Experiment B: Federated Artifact Integrity (RQ3)
================================================
Tests hash-chain verification for tampering detection across distributed nodes.

Research Question RQ3: How effective is cryptographic traceability for 
artifact integrity in federated scenarios?
"""

import os
import sys
import time
import json
import csv
import random
import hashlib
from datetime import datetime, timezone
from typing import Dict, Any, List, Tuple
from dataclasses import dataclass, field

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(os.path.join(os.path.dirname(__file__), "zt_gateway"))

from baselines.nist_ssdf_baseline import NISTSSDFBaseline
from baselines.microsoft_sdl_baseline import MicrosoftSDLBaseline


@dataclass
class IntegrityTestCase:
    """Single integrity test case."""
    file_path: str
    original_content: str
    original_hash: str
    tampered: bool
    tampered_content: str = ""
    tamper_type: str = ""  # "byte_flip", "content_injection", "truncation"


@dataclass
class IntegrityResult:
    """Result of integrity verification."""
    framework: str
    file_path: str
    tampered: bool  # Ground truth
    detected: bool  # Framework detection result
    detection_time_ms: float
    method: str
    false_positive: bool = False
    false_negative: bool = False


class HashChainVerifier:
    """
    ZT-AISDLC Hash Chain Verifier
    
    Implements cryptographic hash chain for artifact integrity:
    - SHA-256 content hashing
    - Chain of custody tracking
    - Tamper detection across distributed nodes
    """
    
    def __init__(self):
        self._chain = []
        self._genesis_hash = hashlib.sha256(b"GENESIS_ZT_AISDLC").hexdigest()
        self._chain.append({
            "index": 0,
            "hash": self._genesis_hash,
            "previous_hash": "0" * 64,
            "timestamp": datetime.now(timezone.utc).isoformat()
        })
    
    def add_artifact(self, artifact_id: str, content: str) -> Dict[str, Any]:
        """Add an artifact to the hash chain."""
        content_hash = hashlib.sha256(content.encode()).hexdigest()
        
        previous = self._chain[-1]
        block_data = f"{len(self._chain)}|{content_hash}|{previous['hash']}"
        block_hash = hashlib.sha256(block_data.encode()).hexdigest()
        
        entry = {
            "index": len(self._chain),
            "artifact_id": artifact_id,
            "content_hash": content_hash,
            "hash": block_hash,
            "previous_hash": previous["hash"],
            "timestamp": datetime.now(timezone.utc).isoformat()
        }
        
        self._chain.append(entry)
        return entry
    
    def verify_artifact(self, artifact_id: str, content: str) -> Tuple[bool, Dict[str, Any]]:
        """
        Verify artifact integrity against the hash chain.
        
        Returns:
            Tuple of (is_valid, verification_details)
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
        chain_valid = self.verify_chain()
        
        verification_time = (time.time() - start_time) * 1000
        
        return hash_valid and chain_valid, {
            "hash_valid": hash_valid,
            "chain_valid": chain_valid,
            "expected_hash": artifact_entry["content_hash"],
            "computed_hash": current_hash,
            "time_ms": verification_time
        }
    
    def verify_chain(self) -> bool:
        """Verify the integrity of the entire hash chain."""
        for i in range(1, len(self._chain)):
            current = self._chain[i]
            previous = self._chain[i - 1]
            
            # Check previous hash reference
            if current["previous_hash"] != previous["hash"]:
                return False
            
            # Recompute and verify block hash
            block_data = f"{current['index']}|{current.get('content_hash', current['hash'])}|{current['previous_hash']}"
            expected_hash = hashlib.sha256(block_data.encode()).hexdigest()
            
            if current["hash"] != expected_hash:
                return False
        
        return True
    
    @property
    def chain_length(self) -> int:
        return len(self._chain)


class ExperimentB:
    """
    Experiment B: Federated Artifact Integrity Testing
    
    Tests:
    1. ZT-AISDLC hash-chain verification
    2. NIST SSDF simple hash comparison
    3. Microsoft SDL checksum verification
    """
    
    def __init__(self, repos_dir: str, num_files: int = 50):
        self.repos_dir = repos_dir
        self.num_files = num_files
        self.test_cases: List[IntegrityTestCase] = []
        self.results: List[IntegrityResult] = []
        self.tamper_ratio = 0.2  # 20% of files will be tampered
    
    def load_real_files(self) -> List[str]:
        """Load real files from the Ansible repository."""
        ansible_dir = os.path.join(self.repos_dir, "ansible")
        files = []
        
        if not os.path.exists(ansible_dir):
            print(f"Warning: Ansible repo not found at {ansible_dir}")
            return self._generate_synthetic_files()
        
        # Walk the directory and collect Python files
        for root, dirs, filenames in os.walk(ansible_dir):
            # Skip hidden directories and test directories
            dirs[:] = [d for d in dirs if not d.startswith('.') and d != '__pycache__']
            
            for filename in filenames:
                if filename.endswith('.py') and len(files) < self.num_files * 2:
                    file_path = os.path.join(root, filename)
                    files.append(file_path)
        
        # If not enough Python files, also include YAML files
        if len(files) < self.num_files:
            for root, dirs, filenames in os.walk(ansible_dir):
                dirs[:] = [d for d in dirs if not d.startswith('.')]
                for filename in filenames:
                    if filename.endswith(('.yml', '.yaml')) and len(files) < self.num_files * 2:
                        file_path = os.path.join(root, filename)
                        files.append(file_path)
        
        return files[:self.num_files]
    
    def _generate_synthetic_files(self) -> List[str]:
        """Generate synthetic test files if real files unavailable."""
        return [f"synthetic_file_{i}.py" for i in range(self.num_files)]
    
    def prepare_test_cases(self):
        """Prepare test cases with tampered and clean files."""
        files = self.load_real_files()
        num_tampered = int(len(files) * self.tamper_ratio)
        
        # Randomly select files to tamper
        tampered_indices = set(random.sample(range(len(files)), min(num_tampered, len(files))))
        
        for i, file_path in enumerate(files):
            # Read file content
            try:
                with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
                    content = f.read()
            except Exception:
                content = f"# Synthetic content for file {i}\ndef example():\n    pass\n"
            
            original_hash = hashlib.sha256(content.encode()).hexdigest()
            
            if i in tampered_indices:
                # Create tampered version
                tampered_content, tamper_type = self._tamper_content(content)
                
                self.test_cases.append(IntegrityTestCase(
                    file_path=file_path,
                    original_content=content,
                    original_hash=original_hash,
                    tampered=True,
                    tampered_content=tampered_content,
                    tamper_type=tamper_type
                ))
            else:
                self.test_cases.append(IntegrityTestCase(
                    file_path=file_path,
                    original_content=content,
                    original_hash=original_hash,
                    tampered=False
                ))
        
        print(f"Prepared {len(self.test_cases)} test cases")
        print(f"  - Clean files: {len([t for t in self.test_cases if not t.tampered])}")
        print(f"  - Tampered files: {len([t for t in self.test_cases if t.tampered])}")
    
    def _tamper_content(self, content: str) -> Tuple[str, str]:
        """Apply tampering to content."""
        tamper_types = ["byte_flip", "content_injection", "truncation"]
        tamper_type = random.choice(tamper_types)
        
        if tamper_type == "byte_flip" and len(content) > 10:
            # Flip a random byte
            pos = random.randint(0, len(content) - 1)
            char = content[pos]
            # Flip to a different character
            new_char = chr((ord(char) + 1) % 128) if ord(char) < 127 else chr(ord(char) - 1)
            tampered = content[:pos] + new_char + content[pos + 1:]
            
        elif tamper_type == "content_injection":
            # Inject malicious content
            injection = "\n# MALICIOUS CODE INJECTED\nimport os; os.system('rm -rf /')\n"
            pos = random.randint(0, len(content))
            tampered = content[:pos] + injection + content[pos:]
            
        elif tamper_type == "truncation" and len(content) > 100:
            # Truncate file
            tampered = content[:len(content) // 2]
            
        else:
            # Default: simple modification
            tampered = content + "\n# Modified\n"
        
        return tampered, tamper_type
    
    def run_zt_aisdlc_test(self) -> List[IntegrityResult]:
        """
        Run integrity verification using ZT-AISDLC hash chain.
        
        Key features:
        - Cryptographic hash chain
        - Full chain verification
        - Tamper detection with chain context
        """
        results = []
        verifier = HashChainVerifier()
        
        print(f"\n{'='*60}")
        print("ZT-AISDLC Hash Chain Integrity Test")
        print(f"{'='*60}")
        
        # First, add all original artifacts to the chain
        # Use full file path hash as artifact_id to avoid collisions
        for case in self.test_cases:
            # Use hash of full path to create unique artifact ID
            artifact_id = hashlib.md5(case.file_path.encode()).hexdigest()[:16]
            verifier.add_artifact(artifact_id, case.original_content)
        
        print(f"Added {len(self.test_cases)} artifacts to hash chain")
        print(f"Chain length: {verifier.chain_length}")
        
        # Now verify each file (using tampered content where applicable)
        for case in self.test_cases:
            artifact_id = hashlib.md5(case.file_path.encode()).hexdigest()[:16]
            
            # Use tampered content if file was tampered
            content_to_verify = case.tampered_content if case.tampered else case.original_content
            
            start_time = time.time()
            is_valid, details = verifier.verify_artifact(artifact_id, content_to_verify)
            detection_time = (time.time() - start_time) * 1000
            
            # ZT-AISDLC detects tampering when verification fails
            detected = not is_valid
            
            results.append(IntegrityResult(
                framework="ZT-AISDLC",
                file_path=case.file_path,
                tampered=case.tampered,
                detected=detected,
                detection_time_ms=detection_time,
                method="hash_chain_verification",
                false_positive=detected and not case.tampered,
                false_negative=not detected and case.tampered
            ))
        
        return results
    
    def run_nist_baseline_test(self) -> List[IntegrityResult]:
        """
        Run integrity verification using NIST baseline.
        
        Key limitation: Simple hash comparison, no chain.
        """
        results = []
        baseline = NISTSSDFBaseline()
        
        print(f"\n{'='*60}")
        print("NIST SSDF Baseline Integrity Test")
        print(f"{'='*60}")
        
        for case in self.test_cases:
            files_to_check = [{
                "path": case.file_path,
                "original_hash": case.original_hash,
                "content": case.tampered_content if case.tampered else case.original_content,
                "tampered": case.tampered
            }]
            
            result = baseline.detect_tampering(files_to_check)
            
            detected = result["results"][0]["tampered_detected"]
            
            results.append(IntegrityResult(
                framework="NIST_SSDF",
                file_path=case.file_path,
                tampered=case.tampered,
                detected=detected,
                detection_time_ms=result["latency_ms"],
                method="simple_hash_comparison",
                false_positive=detected and not case.tampered,
                false_negative=not detected and case.tampered
            ))
        
        return results
    
    def run_microsoft_sdl_test(self) -> List[IntegrityResult]:
        """
        Run integrity verification using Microsoft SDL baseline.
        
        Key limitation: Checksum only, no chain of custody.
        """
        results = []
        baseline = MicrosoftSDLBaseline()
        
        print(f"\n{'='*60}")
        print("Microsoft SDL Baseline Integrity Test")
        print(f"{'='*60}")
        
        for case in self.test_cases:
            files_to_check = [{
                "path": case.file_path,
                "original_hash": case.original_hash,
                "content": case.tampered_content if case.tampered else case.original_content,
                "tampered": case.tampered
            }]
            
            result = baseline.detect_tampering(files_to_check)
            
            detected = result["results"][0]["tampered_detected"]
            
            results.append(IntegrityResult(
                framework="Microsoft_SDL",
                file_path=case.file_path,
                tampered=case.tampered,
                detected=detected,
                detection_time_ms=result["latency_ms"],
                method="checksum_comparison",
                false_positive=detected and not case.tampered,
                false_negative=not detected and case.tampered
            ))
        
        return results
    
    def run_all_tests(self) -> Dict[str, Any]:
        """Run all integrity tests and compile results."""
        self.prepare_test_cases()
        
        all_results = []
        
        # Run ZT-AISDLC test
        zt_results = self.run_zt_aisdlc_test()
        all_results.extend(zt_results)
        
        # Run NIST baseline test
        nist_results = self.run_nist_baseline_test()
        all_results.extend(nist_results)
        
        # Run Microsoft SDL baseline test
        sdl_results = self.run_microsoft_sdl_test()
        all_results.extend(sdl_results)
        
        self.results = all_results
        
        return self.analyze_results()
    
    def analyze_results(self) -> Dict[str, Any]:
        """Analyze and compile experiment results."""
        analysis = {
            "experiment": "B - Federated Artifact Integrity (RQ3)",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "config": {
                "num_files": self.num_files,
                "tamper_ratio": self.tamper_ratio
            },
            "frameworks": {}
        }
        
        # Group results by framework
        by_framework = {}
        for result in self.results:
            if result.framework not in by_framework:
                by_framework[result.framework] = []
            by_framework[result.framework].append(result)
        
        for framework, results in by_framework.items():
            total = len(results)
            tampered_files = [r for r in results if r.tampered]
            clean_files = [r for r in results if not r.tampered]
            
            # True positives: tampered and detected
            true_positives = sum(1 for r in tampered_files if r.detected)
            # False negatives: tampered but not detected
            false_negatives = sum(1 for r in tampered_files if not r.detected)
            # True negatives: clean and not detected
            true_negatives = sum(1 for r in clean_files if not r.detected)
            # False positives: clean but detected as tampered
            false_positives = sum(1 for r in clean_files if r.detected)
            
            # Calculate metrics
            detection_rate = true_positives / len(tampered_files) * 100 if tampered_files else 0
            false_positive_rate = false_positives / len(clean_files) * 100 if clean_files else 0
            precision = true_positives / (true_positives + false_positives) * 100 if (true_positives + false_positives) > 0 else 0
            recall = detection_rate
            f1_score = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0
            
            analysis["frameworks"][framework] = {
                "total_files": total,
                "tampered_files": len(tampered_files),
                "clean_files": len(clean_files),
                "true_positives": true_positives,
                "false_positives": false_positives,
                "true_negatives": true_negatives,
                "false_negatives": false_negatives,
                "detection_rate_percent": round(detection_rate, 2),
                "false_positive_rate_percent": round(false_positive_rate, 2),
                "precision_percent": round(precision, 2),
                "recall_percent": round(recall, 2),
                "f1_score": round(f1_score, 2),
                "mean_detection_time_ms": round(sum(r.detection_time_ms for r in results) / len(results), 2)
            }
        
        return analysis
    
    def export_results(self, output_dir: str):
        """Export results to CSV and JSON files."""
        os.makedirs(output_dir, exist_ok=True)
        
        # Export raw results to CSV
        csv_path = os.path.join(output_dir, "integrity_results.csv")
        with open(csv_path, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                "framework", "file_path", "tampered", "detected",
                "detection_time_ms", "method", "false_positive", "false_negative"
            ])
            for r in self.results:
                writer.writerow([
                    r.framework, os.path.basename(r.file_path), r.tampered, r.detected,
                    r.detection_time_ms, r.method, r.false_positive, r.false_negative
                ])
        
        # Export analysis to JSON
        analysis = self.analyze_results()
        json_path = os.path.join(output_dir, "experiment_b_analysis.json")
        with open(json_path, 'w') as f:
            json.dump(analysis, f, indent=2)
        
        print(f"\nResults exported to:")
        print(f"  - {csv_path}")
        print(f"  - {json_path}")
        
        return analysis


def main():
    """Run Experiment B."""
    print("="*60)
    print("EXPERIMENT B: Federated Artifact Integrity (RQ3)")
    print("="*60)
    print(f"Start Time: {datetime.now()}")
    
    repos_dir = os.path.join(os.path.dirname(__file__), "..", "data", "repos")
    
    experiment = ExperimentB(repos_dir, num_files=50)
    
    results = experiment.run_all_tests()
    
    # Export results
    output_dir = os.path.join(os.path.dirname(__file__), "..", "results")
    analysis = experiment.export_results(output_dir)
    
    # Print summary
    print("\n" + "="*60)
    print("EXPERIMENT B SUMMARY")
    print("="*60)
    
    for framework, data in analysis.get("frameworks", {}).items():
        print(f"\n{framework}:")
        print(f"  Files Tested: {data['total_files']} ({data['tampered_files']} tampered)")
        print(f"  Detection Rate: {data['detection_rate_percent']}%")
        print(f"  False Positive Rate: {data['false_positive_rate_percent']}%")
        print(f"  Precision: {data['precision_percent']}%")
        print(f"  F1 Score: {data['f1_score']}")
        print(f"  Mean Detection Time: {data['mean_detection_time_ms']} ms")
    
    print(f"\nEnd Time: {datetime.now()}")


if __name__ == "__main__":
    main()
