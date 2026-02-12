# Experiment Protocol

## Title

Integrating Zero-Trust Principles into the AI Software Development
Life Cycle for Federated Edge AI Systems

## Research Question

**RQ**: Does integrating Zero-Trust principles into the AI-SDLC improve
the security posture of federated edge AI systems without unacceptable
degradation in model performance or training efficiency?

## Hypotheses

**H1** (Security): ZT-AI-SDLC achieves higher attack detection rate than
standard FedAvg under identical adversarial conditions.

**H2** (Accuracy): ZT-AI-SDLC maintains accuracy within 5% of baseline
under attack-free conditions.

**H3** (Resilience): ZT-AI-SDLC exhibits less accuracy degradation than
baseline when subjected to model poisoning and node compromise attacks.

**H4** (Overhead): The latency overhead introduced by ZT-AI-SDLC remains
below 200% of baseline per-round processing time.

## Independent Variables

| Variable | Levels | Description |
|----------|--------|-------------|
| Framework | ZT-AI-SDLC, Baseline FedAvg | Treatment vs. control |
| Attack presence | None, Label Flip, Gradient Scaling | Threat scenario |
| Non-IID degree | α ∈ {0.1, 0.5, 1.0} | Data heterogeneity |
| Byzantine fraction | 0%, 20%, 40% | Proportion of malicious nodes |

## Dependent Variables

| Variable | Unit | Higher/Lower Better |
|----------|------|-------------------|
| Global accuracy | % | Higher |
| Detection rate | % | Higher |
| False positive rate | % | Lower |
| Per-round latency | ms | Lower |
| Accuracy degradation under attack | Δ% | Lower (less degradation) |
| Trust score convergence time | rounds | Lower |

## Controlled Variables

| Variable | Value | Justification |
|----------|-------|---------------|
| Model architecture | MLP (78→128→64→15) | Sufficient for CICIDS2017 |
| Dataset | CICIDS2017 | Real-world network IDS data |
| Num nodes | 5 | Matches single-GPU constraint |
| Rounds | 50 | Convergence observed by round 30 |
| Local epochs | 2 | Standard FL setting |
| Batch size | 64 | Memory-constrained for RTX 4000 |
| Learning rate | 0.01 | Tuned via preliminary experiments |
| Repetitions | 10 | Statistical power for Welch's t-test |
| Random seed | 42 + rep_index | Reproducibility |

## Hardware

- **GPU**: NVIDIA RTX 4000 Ada (20GB VRAM)
- **Simulation**: Docker containers sharing GPU via nvidia-docker
- **Note**: Docker-based simulation introduces container scheduling
  latency that does not exist in real distributed deployments.
  Latency measurements include this artifact.

## Statistical Analysis

- **Primary test**: Welch's t-test (unequal variances)
- **Significance level**: α = 0.05
- **Effect size**: Cohen's d
- **Multiple comparisons**: Bonferroni correction when >3 comparisons
- **Power analysis**: 10 repetitions provides 80% power for large effects
  (d ≥ 0.8). May be underpowered for small effects — noted as limitation.

## Experimental Matrix

| Exp# | Framework | Attack | α | Byz% | Metric Focus |
|------|-----------|--------|---|------|-------------|
| E1 | Baseline | None | 0.5 | 0% | Accuracy baseline |
| E2 | ZT | None | 0.5 | 0% | Overhead measurement |
| E3 | Baseline | Label Flip | 0.5 | 20% | Vulnerability baseline |
| E4 | ZT | Label Flip | 0.5 | 20% | Detection + resilience |
| E5 | Baseline | Gradient Scale | 0.5 | 20% | Vulnerability baseline |
| E6 | ZT | Gradient Scale | 0.5 | 20% | Detection + resilience |
| E7 | ZT | Label Flip | 0.5 | 40% | High Byzantine resilience |
| E8 | ZT | None | 0.1 | 0% | Non-IID impact on ZT |
| E9 | ZT | None | 1.0 | 0% | IID impact on ZT |

## Reporting

Results will be reported as:
- Mean ± standard deviation across 10 repetitions
- Comparison tables with statistical significance
- Learning curves (accuracy vs. round)
- Trust score trajectories under attack
- Gate activation heatmaps
