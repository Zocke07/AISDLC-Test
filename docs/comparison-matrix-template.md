# Comparison Matrix: ZT-AI-SDLC vs. Baseline (Standard FedAvg)

## Framework Comparison

| Dimension | ZT-AI-SDLC | Baseline (FedAvg) |
|-----------|-----------|-------------------|
| **Identity** | X.509 certificates + JWT agents | None |
| **Trust Model** | EMA-based continuous trust scoring | Implicit trust (all equal) |
| **Validation** | 6-gate pipeline (fail-fast) | None |
| **Aggregation** | Trust-weighted with Krum prefilter | Simple weighted average |
| **Artifact Integrity** | HMAC-SHA256 signed + hash chain | Unsigned |
| **Provenance** | Full chain tracking | None |
| **Audit** | Continuous + periodic deep audit | None |
| **Byzantine Tolerance** | Active detection + quarantine | None (vulnerable) |
| **Least Privilege** | Role-based with 5 agent roles | N/A |
| **Default Posture** | Deny (must pass all gates) | Accept (all updates) |

## Expected Metric Comparison

| Metric | ZT-AI-SDLC (Expected) | Baseline (Expected) | Note |
|--------|----------------------|--------------------|----|
| Clean accuracy | ~95% (±1%) | ~95% (±1%) | Parity expected without attacks |
| Accuracy under attack | ~88-92% | ~60-75% | ZT should be significantly better |
| Detection rate | >85% | N/A | Baseline has no detection |
| False positive rate | <10% | N/A | Baseline has no validation |
| Per-round latency | 1.5-2.5x baseline | 1.0x | ZT overhead from 6 gates |
| Convergence rounds | ~30-35 | ~25-30 | Slightly slower (trust warmup) |
| Trust convergence | ~10 rounds | N/A | Time for trust to reach steady state |

## Attack Resilience Comparison

| Attack | ZT-AI-SDLC Defense | Baseline Response |
|--------|-------------------|-------------------|
| Label Flip (T-1) | Gate 4 + Gate 5 detect anomalous gradients | No detection; accuracy degrades |
| Gradient Scaling (T-1) | Gate 4 detects magnitude violation | No detection; model diverges |
| Compromised Node (T-2) | Gate 5 detects behavioral shift; trust decays | No detection |
| Artifact Tampering (T-3) | Gate 3 detects signature mismatch | No signing; successful tampering |
| Unauthorized API (T-4) | PEP-4 blocks; JWT validation | No auth; open access |
| Rogue Agent (T-5) | Role-based authorization | No agents; no roles |
| Sybil (T-6) | Registration rate limiting + correlation | No detection |
| Free-Riding (T-7) | Gate 4 detects near-zero magnitude | Not detected |
| Model Inversion (T-8) | Gradient exposure minimized by artifact signing | Full gradient exposure |
| Replay (T-10) | Gate 2 nonce/timestamp check | No freshness validation |

## Cost-Benefit Analysis

| Factor | ZT-AI-SDLC Cost | ZT-AI-SDLC Benefit |
|--------|-----------------|-------------------|
| Computational | +50-150% per round | Attack detection |
| Complexity | 6 additional components | Defense in depth |
| Setup | Certificate + key management | Identity assurance |
| Storage | Audit trail + provenance | Forensic capability |
| Convergence | +5-10 rounds | Trust-verified convergence |

## Statistical Comparison Framework

All comparisons use:
- **Test**: Welch's t-test (p < 0.05)
- **Effect size**: Cohen's d (small=0.2, medium=0.5, large=0.8)
- **Repetitions**: 10 per condition
- **Correction**: Bonferroni for multiple comparisons
