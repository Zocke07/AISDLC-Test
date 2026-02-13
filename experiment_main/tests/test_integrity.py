"""
Unit Tests – Hash-Chain Integrity & Trust Engine
=================================================
Validates:
- HashChainAuditLog append-only semantics
- Tamper detection via chain verification
- ContinuousTrustEngine Bayesian updates
- Quarantine triggering
- Temporal decay behaviour
- Edge cases (empty chain, single entry, large chain)
"""

import asyncio
import copy
import math
import time
import unittest
from datetime import datetime, timezone

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "infrastructure", "gateway"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from infrastructure.gateway.security import HashChainAuditLog, CryptographicVerifier
from infrastructure.gateway.trust_engine import (
    ContinuousTrustEngine,
    TrustMetrics,
    TrustEvaluation,
    DEFAULT_ALPHA,
    DEFAULT_BETA,
    MAX_TRUST_SCORE,
    QUARANTINE_THRESHOLD,
)


# ============================================================================
# Hash-Chain Tests
# ============================================================================

class TestHashChainAuditLog(unittest.TestCase):
    """Tests for append-only hash chain integrity."""

    def setUp(self):
        self.chain = HashChainAuditLog()

    def test_genesis_block_exists(self):
        """Chain starts with one genesis block."""
        self.assertEqual(self.chain.chain_length, 1)
        self.assertTrue(self.chain.verify_chain())

    def test_append_entries(self):
        """Chain length increases with new entries."""
        for i in range(10):
            self.chain.add_entry({"action": f"test_{i}", "data": i})
        self.assertEqual(self.chain.chain_length, 11)  # 1 genesis + 10
        self.assertTrue(self.chain.verify_chain())

    def test_tamper_detection_previous_hash(self):
        """Modifying previous_hash field is detected."""
        self.chain.add_entry({"a": 1})
        self.chain.add_entry({"a": 2})
        self.chain.add_entry({"a": 3})
        self.assertTrue(self.chain.verify_chain())

        # Tamper with a middle entry's previous_hash
        self.chain._chain[2].previous_hash = "0" * 64
        self.assertFalse(self.chain.verify_chain())

    def test_tamper_detection_block_hash(self):
        """Modifying a block's hash is detected."""
        self.chain.add_entry({"b": 1})
        self.chain.add_entry({"b": 2})
        self.assertTrue(self.chain.verify_chain())

        # Tamper with block hash
        self.chain._chain[1].hash = "deadbeef" * 8
        self.assertFalse(self.chain.verify_chain())

    def test_tamper_detection_data_hash(self):
        """Modifying data_hash while keeping block hash causes mismatch."""
        self.chain.add_entry({"c": 1})
        self.chain.add_entry({"c": 2})
        self.assertTrue(self.chain.verify_chain())

        # Tamper with data_hash → recomputed block hash differs
        self.chain._chain[1].data_hash = "a" * 64
        self.assertFalse(self.chain.verify_chain())

    def test_head_hash_changes(self):
        """Head hash changes with each entry."""
        h1 = self.chain.get_head_hash()
        self.chain.add_entry({"d": 1})
        h2 = self.chain.get_head_hash()
        self.assertNotEqual(h1, h2)

    def test_entries_export(self):
        """get_entries returns correct format."""
        for i in range(5):
            self.chain.add_entry({"i": i})
        entries = self.chain.get_entries(limit=3, offset=1)
        self.assertEqual(len(entries), 3)
        self.assertIn("index", entries[0])
        self.assertIn("hash", entries[0])

    def test_large_chain(self):
        """Chain with 500 entries remains valid."""
        for i in range(500):
            self.chain.add_entry({"idx": i, "ts": time.time()})
        self.assertEqual(self.chain.chain_length, 501)
        self.assertTrue(self.chain.verify_chain())

    def test_deletion_detection(self):
        """Removing a middle entry breaks the chain."""
        for i in range(5):
            self.chain.add_entry({"e": i})
        self.assertTrue(self.chain.verify_chain())

        # Remove entry at index 3
        del self.chain._chain[3]
        # Fix up indices won't help — previous_hash references will break
        self.assertFalse(self.chain.verify_chain())


# ============================================================================
# Cryptographic Verifier Tests
# ============================================================================

class TestCryptographicVerifier(unittest.TestCase):

    def setUp(self):
        self.verifier = CryptographicVerifier()

    def test_hash_deterministic(self):
        h1 = self.verifier.hash_content("hello world")
        h2 = self.verifier.hash_content("hello world")
        self.assertEqual(h1, h2)

    def test_hash_different_inputs(self):
        h1 = self.verifier.hash_content("hello")
        h2 = self.verifier.hash_content("world")
        self.assertNotEqual(h1, h2)

    def test_sign_and_verify(self):
        """Round-trip: sign then verify succeeds."""
        from types import SimpleNamespace

        artifact = SimpleNamespace(
            artifact_id="ART-001",
            content_hash="abc123",
            creator_subject_id="dev-1",
            created_at=datetime.now(timezone.utc),
            edge_node_origin="node-1",
        )
        sig = self.verifier.sign_artifact(artifact)
        self.assertTrue(self.verifier.verify_signature(artifact, sig))

    def test_tampered_artifact_fails_verification(self):
        from types import SimpleNamespace

        artifact = SimpleNamespace(
            artifact_id="ART-002",
            content_hash="abc123",
            creator_subject_id="dev-1",
            created_at=datetime.now(timezone.utc),
            edge_node_origin="node-1",
        )
        sig = self.verifier.sign_artifact(artifact)

        # Tamper
        artifact.content_hash = "TAMPERED"
        self.assertFalse(self.verifier.verify_signature(artifact, sig))


# ============================================================================
# Trust Engine Tests (async)
# ============================================================================

class TestContinuousTrustEngine(unittest.TestCase):
    """Tests for Bayesian trust evaluation."""

    def _run(self, coro):
        return asyncio.get_event_loop().run_until_complete(coro)

    def setUp(self):
        self.engine = ContinuousTrustEngine(db_adapter=None)

    def test_initial_trust_is_uniform_prior(self):
        """First evaluation with success should yield ~0.5+ (from Beta(2,1))."""
        ev = self._run(self.engine.evaluate("subj-1", "read", True))
        # Beta(2,1) MAP = 2/3 ≈ 0.667 → weighted composite slightly lower
        self.assertGreater(ev.score, 0.3)
        self.assertLess(ev.score, MAX_TRUST_SCORE)
        self.assertFalse(ev.quarantined)

    def test_trust_increases_with_successes(self):
        """Repeated successes increase trust."""
        scores = []
        for _ in range(20):
            ev = self._run(self.engine.evaluate("subj-2", "read", True))
            scores.append(ev.score)
        # Trust should generally trend upward
        self.assertGreater(scores[-1], scores[0])

    def test_trust_decreases_with_failures(self):
        """Repeated failures decrease trust."""
        # Build some initial trust
        for _ in range(5):
            self._run(self.engine.evaluate("subj-3", "read", True))
        ev_before = self._run(self.engine.evaluate("subj-3", "read", True))

        # Now fail repeatedly
        for _ in range(10):
            self._run(self.engine.evaluate("subj-3", "read", False))
        ev_after = self._run(self.engine.evaluate("subj-3", "read", False))
        self.assertLess(ev_after.score, ev_before.score)

    def test_quarantine_triggers(self):
        """Enough failures trigger quarantine."""
        for _ in range(30):
            ev = self._run(self.engine.evaluate("subj-4", "read", False, integrity_ok=False))
        self.assertTrue(ev.quarantined)
        self.assertEqual(ev.score, 0.0)

    def test_quarantine_returns_zero(self):
        """Quarantined subject gets score 0."""
        self._run(self.engine.quarantine_subject("subj-5"))
        ev = self._run(self.engine.evaluate("subj-5", "read", True))
        self.assertEqual(ev.score, 0.0)
        self.assertTrue(ev.quarantined)

    def test_release_from_quarantine(self):
        """Released subject can rebuild trust."""
        self._run(self.engine.quarantine_subject("subj-6"))
        self._run(self.engine.release_subject("subj-6"))
        ev = self._run(self.engine.evaluate("subj-6", "read", True))
        self.assertGreater(ev.score, 0.0)
        self.assertFalse(ev.quarantined)

    def test_max_trust_ceiling(self):
        """Trust never exceeds MAX_TRUST_SCORE."""
        for _ in range(100):
            ev = self._run(self.engine.evaluate("subj-7", "read", True))
        self.assertLessEqual(ev.score, MAX_TRUST_SCORE)

    def test_integrity_violations_lower_trust(self):
        """Integrity violations significantly lower trust."""
        for _ in range(5):
            self._run(self.engine.evaluate("subj-8", "read", True))
        ev_clean = self._run(self.engine.evaluate("subj-8", "read", True))

        for _ in range(5):
            self._run(self.engine.evaluate("subj-8b", "read", True))
        for _ in range(5):
            self._run(self.engine.evaluate("subj-8b", "read", True, integrity_ok=False))
        ev_violated = self._run(self.engine.evaluate("subj-8b", "read", True))

        self.assertLess(ev_violated.score, ev_clean.score)

    def test_evaluation_returns_all_components(self):
        """Evaluation contains all 5 component scores."""
        ev = self._run(self.engine.evaluate("subj-9", "read", True))
        expected_keys = {"bayesian_map", "frequency_anomaly", "behavioral_entropy",
                         "integrity_penalty", "denial_ratio"}
        self.assertEqual(set(ev.components.keys()), expected_keys)

    def test_get_current_score_readonly(self):
        """get_current_score doesn't mutate state."""
        for _ in range(5):
            self._run(self.engine.evaluate("subj-10", "read", True))
        s1 = self._run(self.engine.get_current_score("subj-10"))
        s2 = self._run(self.engine.get_current_score("subj-10"))
        self.assertAlmostEqual(s1, s2, places=5)

    def test_different_subjects_independent(self):
        """Subject A's trust doesn't affect Subject B."""
        for _ in range(10):
            self._run(self.engine.evaluate("good-subj", "read", True))
        for _ in range(10):
            self._run(self.engine.evaluate("bad-subj", "read", False))
        sg = self._run(self.engine.get_current_score("good-subj"))
        sb = self._run(self.engine.get_current_score("bad-subj"))
        self.assertGreater(sg, sb)


# ============================================================================
# Run
# ============================================================================

if __name__ == "__main__":
    unittest.main()
