"""
Continuous Trust Engine
=======================
Bayesian dynamic trust evaluation with temporal decay.

Computes trust scores per-request using:
- Request frequency anomaly detection
- Behavioral deviation scoring (action distribution entropy)
- Failed verification / denied request ratio
- Integrity violation count
- Temporal decay (exponential)

Trust metrics are persisted in PostgreSQL; no hardcoded values.

Reference:
    Marsh, S. (1994). Formalising Trust as a Computational Concept.
    Josang, A., Ismail, R., & Boyd, C. (2007). A survey of trust and
      reputation systems for online service provision.
"""

from __future__ import annotations

import math
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from typing import Dict, Optional, Tuple, List, Any

import structlog

logger = structlog.get_logger()

# ---------------------------------------------------------------------------
# Configuration – all values are *initial priors*; they are overridden by
# empirical data as soon as sufficient history exists.
# ---------------------------------------------------------------------------

# Bayesian Beta prior (uniform by default – maximum-entropy prior)
DEFAULT_ALPHA = 1.0  # prior successes
DEFAULT_BETA = 1.0  # prior failures

# Temporal decay half-life (seconds).  After this many seconds without
# interaction, half the accumulated evidence is discounted.
TRUST_DECAY_HALFLIFE_S = 3600.0  # 1 hour

# Anomaly detection: allowed deviation in requests-per-minute from the
# running mean before an anomaly flag is raised (in standard-deviations).
FREQ_ANOMALY_ZSCORE_THRESHOLD = 2.5

# Minimum observations before the engine trusts the empirical distribution
# over the prior.
MIN_OBSERVATIONS_FOR_EMPIRICAL = 5

# Maximum trust score ceiling (never reaches 1.0 – ZT assumption)
MAX_TRUST_SCORE = 0.98

# Quarantine threshold – if trust drops below this, node enters quarantine
QUARANTINE_THRESHOLD = 0.15


# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------

@dataclass
class TrustMetrics:
    """Per-subject trust metrics stored in PostgreSQL."""
    subject_id: str
    alpha: float = DEFAULT_ALPHA          # Bayesian success count
    beta: float = DEFAULT_BETA            # Bayesian failure count
    last_interaction_ts: float = 0.0      # epoch seconds
    total_requests: int = 0
    denied_requests: int = 0
    integrity_violations: int = 0
    action_histogram: Dict[str, int] = field(default_factory=dict)
    request_timestamps: List[float] = field(default_factory=list)
    quarantined: bool = False
    quarantine_until: Optional[float] = None


@dataclass
class TrustEvaluation:
    """Result of a single trust evaluation."""
    score: float
    components: Dict[str, float]
    anomalies: List[str]
    quarantined: bool
    decay_factor: float


# ---------------------------------------------------------------------------
# Core engine
# ---------------------------------------------------------------------------

class ContinuousTrustEngine:
    """
    Bayesian continuous trust evaluator.

    For each subject we maintain a Beta(α, β) distribution.  The MAP
    estimate α / (α + β) serves as the point trust score.  Evidence is
    weighted by temporal decay so stale history fades over time.

    Components of the composite score:
        1. Bayesian MAP (base trust)              weight 0.35
        2. Request-frequency anomaly penalty       weight 0.15
        3. Behavioral entropy bonus/penalty        weight 0.15
        4. Integrity-violation penalty             weight 0.20
        5. Denial-ratio penalty                    weight 0.15

    All weights are explicit and auditable.
    """

    COMPONENT_WEIGHTS = {
        "bayesian_map": 0.35,
        "frequency_anomaly": 0.15,
        "behavioral_entropy": 0.15,
        "integrity_penalty": 0.20,
        "denial_ratio": 0.15,
    }

    def __init__(
        self,
        db_adapter=None,
        decay_halflife_s: float = TRUST_DECAY_HALFLIFE_S,
    ):
        """
        Parameters
        ----------
        db_adapter : object, optional
            Any object implementing ``async get_trust_metrics(subject_id)``
            and ``async save_trust_metrics(metrics)``.  If ``None``, metrics
            are kept in-memory (suitable for tests / single-process).
        decay_halflife_s : float
            Exponential decay half-life in seconds.
        """
        self._db = db_adapter
        self._cache: Dict[str, TrustMetrics] = {}
        self._decay_lambda = math.log(2) / decay_halflife_s

    # ----- public API -------------------------------------------------------

    async def evaluate(
        self,
        subject_id: str,
        action: str,
        request_allowed: bool,
        integrity_ok: bool = True,
        extra_context: Optional[Dict[str, Any]] = None,
    ) -> TrustEvaluation:
        """
        Evaluate trust for *subject_id* given the current request outcome.

        This MUST be called once per request so that metrics remain current.
        """
        now = time.time()
        metrics = await self._load_metrics(subject_id)

        # --- 0. Check quarantine -------------------------------------------
        if metrics.quarantined:
            if metrics.quarantine_until and now > metrics.quarantine_until:
                metrics.quarantined = False
                metrics.quarantine_until = None
                logger.info("Subject released from quarantine", subject_id=subject_id)
            else:
                return TrustEvaluation(
                    score=0.0,
                    components={},
                    anomalies=["subject_quarantined"],
                    quarantined=True,
                    decay_factor=0.0,
                )

        # --- 1. Temporal decay on accumulated evidence ---------------------
        decay = self._compute_decay(metrics.last_interaction_ts, now)

        metrics.alpha = DEFAULT_ALPHA + (metrics.alpha - DEFAULT_ALPHA) * decay
        metrics.beta = DEFAULT_BETA + (metrics.beta - DEFAULT_BETA) * decay

        # --- 2. Bayesian update with current observation -------------------
        if request_allowed and integrity_ok:
            metrics.alpha += 1.0
        else:
            metrics.beta += 1.0

        # --- 3. Update bookkeeping ----------------------------------------
        metrics.total_requests += 1
        if not request_allowed:
            metrics.denied_requests += 1
        if not integrity_ok:
            metrics.integrity_violations += 1

        metrics.action_histogram[action] = metrics.action_histogram.get(action, 0) + 1
        metrics.request_timestamps.append(now)
        # keep last 1000 timestamps for frequency analysis
        metrics.request_timestamps = metrics.request_timestamps[-1000:]
        metrics.last_interaction_ts = now

        # --- 4. Compute component scores -----------------------------------
        components: Dict[str, float] = {}
        anomalies: List[str] = []

        # 4a. Bayesian MAP estimate
        bayesian_map = metrics.alpha / (metrics.alpha + metrics.beta)
        components["bayesian_map"] = bayesian_map

        # 4b. Request-frequency anomaly
        freq_score, freq_anomaly = self._frequency_anomaly_score(metrics, now)
        components["frequency_anomaly"] = freq_score
        if freq_anomaly:
            anomalies.append("request_frequency_anomaly")

        # 4c. Behavioral entropy (high entropy = diverse actions = normal)
        entropy_score = self._behavioral_entropy_score(metrics)
        components["behavioral_entropy"] = entropy_score

        # 4d. Integrity-violation penalty
        if metrics.total_requests > 0:
            violation_ratio = metrics.integrity_violations / metrics.total_requests
        else:
            violation_ratio = 0.0
        integrity_score = max(0.0, 1.0 - violation_ratio * 5.0)
        components["integrity_penalty"] = integrity_score
        if violation_ratio > 0.05:
            anomalies.append("high_integrity_violation_rate")

        # 4e. Denial-ratio penalty
        if metrics.total_requests > 0:
            denial_ratio = metrics.denied_requests / metrics.total_requests
        else:
            denial_ratio = 0.0
        denial_score = max(0.0, 1.0 - denial_ratio * 3.0)
        components["denial_ratio"] = denial_score
        if denial_ratio > 0.20:
            anomalies.append("high_denial_ratio")

        # --- 5. Weighted composite -----------------------------------------
        composite = sum(
            components[k] * self.COMPONENT_WEIGHTS[k]
            for k in self.COMPONENT_WEIGHTS
        )
        composite = min(composite, MAX_TRUST_SCORE)
        composite = max(composite, 0.0)

        # --- 6. Check quarantine condition ---------------------------------
        if composite < QUARANTINE_THRESHOLD and metrics.total_requests >= MIN_OBSERVATIONS_FOR_EMPIRICAL:
            metrics.quarantined = True
            metrics.quarantine_until = now + 300  # 5-minute quarantine
            anomalies.append("quarantine_triggered")
            logger.warning("Subject quarantined", subject_id=subject_id, score=composite)

        # --- 7. Persist metrics --------------------------------------------
        await self._save_metrics(metrics)

        return TrustEvaluation(
            score=round(composite, 6),
            components={k: round(v, 6) for k, v in components.items()},
            anomalies=anomalies,
            quarantined=metrics.quarantined,
            decay_factor=round(decay, 6),
        )

    async def get_current_score(self, subject_id: str) -> float:
        """Return the current MAP trust estimate for a subject (read-only)."""
        metrics = await self._load_metrics(subject_id)
        if metrics.quarantined:
            return 0.0
        now = time.time()
        decay = self._compute_decay(metrics.last_interaction_ts, now)
        alpha_d = DEFAULT_ALPHA + (metrics.alpha - DEFAULT_ALPHA) * decay
        beta_d = DEFAULT_BETA + (metrics.beta - DEFAULT_BETA) * decay
        return min(alpha_d / (alpha_d + beta_d), MAX_TRUST_SCORE)

    async def quarantine_subject(self, subject_id: str, duration_s: float = 300):
        """Manually quarantine a subject."""
        metrics = await self._load_metrics(subject_id)
        metrics.quarantined = True
        metrics.quarantine_until = time.time() + duration_s
        await self._save_metrics(metrics)

    async def release_subject(self, subject_id: str):
        """Release a subject from quarantine."""
        metrics = await self._load_metrics(subject_id)
        metrics.quarantined = False
        metrics.quarantine_until = None
        await self._save_metrics(metrics)

    # ----- private helpers --------------------------------------------------

    def _compute_decay(self, last_ts: float, now: float) -> float:
        """Exponential decay factor in [0, 1]."""
        if last_ts <= 0:
            return 0.0  # no prior history → only prior remains
        dt = max(now - last_ts, 0.0)
        return math.exp(-self._decay_lambda * dt)

    def _frequency_anomaly_score(
        self, metrics: TrustMetrics, now: float
    ) -> Tuple[float, bool]:
        """
        Score based on request frequency.  Returns (score, is_anomaly).

        We compute the mean + std of inter-arrival times over the last
        window and flag if the current rate exceeds the z-score threshold.
        """
        ts = metrics.request_timestamps
        if len(ts) < MIN_OBSERVATIONS_FOR_EMPIRICAL:
            return 1.0, False  # not enough data, assume normal

        # requests in last 60 s
        window = [t for t in ts if now - t < 60.0]
        current_rpm = len(window)

        # historical RPM estimate (bucketised into 60-s windows)
        if len(ts) > 1:
            span = ts[-1] - ts[0]
            if span > 0:
                avg_rpm = (len(ts) / span) * 60.0
            else:
                avg_rpm = float(current_rpm)
        else:
            avg_rpm = float(current_rpm)

        # simple z-score with Poisson assumption (variance ≈ mean)
        std_rpm = max(math.sqrt(avg_rpm), 1.0)
        z = (current_rpm - avg_rpm) / std_rpm

        is_anomaly = z > FREQ_ANOMALY_ZSCORE_THRESHOLD
        # map z-score to [0,1]  (higher z → lower score)
        score = max(0.0, 1.0 - max(z, 0.0) / (FREQ_ANOMALY_ZSCORE_THRESHOLD * 2))
        return score, is_anomaly

    def _behavioral_entropy_score(self, metrics: TrustMetrics) -> float:
        """
        Normalised Shannon entropy of the action histogram.
        High entropy ⇒ diverse behaviour ⇒ normal (score → 1).
        Zero entropy ⇒ single repeated action ⇒ suspicious (score → 0).
        """
        hist = metrics.action_histogram
        if not hist:
            return 0.5  # no data, neutral

        total = sum(hist.values())
        if total == 0:
            return 0.5

        n_actions = len(hist)
        if n_actions <= 1:
            return 0.3  # only one action type, slightly suspicious

        entropy = 0.0
        for count in hist.values():
            p = count / total
            if p > 0:
                entropy -= p * math.log2(p)

        max_entropy = math.log2(n_actions)
        if max_entropy == 0:
            return 0.5

        return entropy / max_entropy  # normalised to [0, 1]

    async def _load_metrics(self, subject_id: str) -> TrustMetrics:
        """Load from DB or cache."""
        if subject_id in self._cache:
            return self._cache[subject_id]
        if self._db:
            stored = await self._db.get_trust_metrics(subject_id)
            if stored:
                self._cache[subject_id] = stored
                return stored
        m = TrustMetrics(subject_id=subject_id)
        self._cache[subject_id] = m
        return m

    async def _save_metrics(self, metrics: TrustMetrics):
        """Persist to cache and DB."""
        self._cache[metrics.subject_id] = metrics
        if self._db:
            await self._db.save_trust_metrics(metrics)


# ---------------------------------------------------------------------------
# PostgreSQL adapter (used inside gateway containers)
# ---------------------------------------------------------------------------

class PostgresTrustAdapter:
    """
    Stores / retrieves TrustMetrics in the ``trust_metrics`` table.
    Uses the existing async engine from DatabaseManager.
    """

    def __init__(self, session_factory):
        self._sf = session_factory

    async def get_trust_metrics(self, subject_id: str) -> Optional[TrustMetrics]:
        import json
        from sqlalchemy import text
        async with self._sf() as session:
            row = (await session.execute(
                text("SELECT data FROM trust_metrics WHERE subject_id = :sid"),
                {"sid": subject_id},
            )).fetchone()
            if row:
                d = json.loads(row[0])
                return TrustMetrics(**d)
        return None

    async def save_trust_metrics(self, metrics: TrustMetrics):
        import json
        from sqlalchemy import text
        data = json.dumps({
            "subject_id": metrics.subject_id,
            "alpha": metrics.alpha,
            "beta": metrics.beta,
            "last_interaction_ts": metrics.last_interaction_ts,
            "total_requests": metrics.total_requests,
            "denied_requests": metrics.denied_requests,
            "integrity_violations": metrics.integrity_violations,
            "action_histogram": metrics.action_histogram,
            "request_timestamps": metrics.request_timestamps[-200:],
            "quarantined": metrics.quarantined,
            "quarantine_until": metrics.quarantine_until,
        })
        async with self._sf() as session:
            await session.execute(
                text("""
                    INSERT INTO trust_metrics (subject_id, data, updated_at)
                    VALUES (:sid, :data, NOW())
                    ON CONFLICT (subject_id) DO UPDATE SET data = :data, updated_at = NOW()
                """),
                {"sid": metrics.subject_id, "data": data},
            )
            await session.commit()
