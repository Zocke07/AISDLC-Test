# ZT-AI-SDLC Known Limitations and Weaknesses

This document critically identifies limitations of the ZT-AI-SDLC framework, the experimental design, and the research contribution. These are stated honestly for thesis reviewers.

---

## 1. Fundamental Architectural Limitations

### 1.1 Simulated Edge Environment
- Edge nodes are Docker containers on a single machine, not actual edge devices (Jetson, RPi, mobile)
- **Impact**: Network latency, memory constraints, and hardware heterogeneity are simulated approximations, not real-world measurements
- **Mitigation**: Docker resource limits (`--memory`, `--cpus`) approximate resource constraints; network delay injection via `tc` simulates latency
- **Reviewer criticism expected**: "Results may not generalize to actual edge hardware"

### 1.2 Single-GPU Aggregation
- The RTX 4000 Ada is used for aggregation AND time-shared for node training
- **Impact**: Concurrent training across N nodes is serialized, introducing artificial latency
- **Mitigation**: Latency measurements exclude scheduling overhead; report wall-clock time separately
- **Reviewer criticism expected**: "Latency overhead measurements may be artifacts of GPU time-sharing"

### 1.3 Scale Limitation
- Experiments use 5-10 edge nodes maximum
- **Impact**: Byzantine-tolerant algorithms (Krum) have theoretical guarantees requiring f < n/3; with 5 nodes this means at most 1 compromised node for guaranteed correctness
- **Mitigation**: State scalability as future work; provide theoretical analysis for larger N
- **Reviewer criticism expected**: "How does this scale to hundreds of edge nodes?"

---

## 2. Zero-Trust Layer Limitations

### 2.1 Trust Score Model Simplicity
- The exponential moving average trust model `T(t) = αT(t-1) + (1-α)V(t)` is deliberately simple
- **Impact**: May not capture complex attack patterns (e.g., slow-burn poisoning that stays within bounds per round)
- **Mitigation**: Simplicity is justified for experimental clarity; more sophisticated models (Bayesian, ML-based) are Future Work
- **Reviewer criticism expected**: "Why not use ML-based trust evaluation?"

### 2.2 Statistical Bounds as Proxy for Trust
- Gate 4 uses L2 norm bounds (μ±3σ) which assumes gradient norms are approximately Gaussian
- **Impact**: Non-Gaussian gradient distributions (which occur with non-IID data) may cause false positives
- **Mitigation**: Report false positive rate explicitly; adjust σ multiplier as hyperparameter
- **Reviewer criticism expected**: "The Gaussian assumption is unrealistic for non-IID federated settings"

### 2.3 No Hardware Root of Trust
- Node attestation is software-simulated (Docker container properties), not hardware-based (TPM, SGX)
- **Impact**: A sufficiently sophisticated attacker could forge attestation
- **Mitigation**: Explicitly scoped as simulation; hardware attestation noted as deployment requirement
- **Reviewer criticism expected**: "Software attestation provides no real security guarantee"

---

## 3. Experimental Design Limitations

### 3.1 Attack Realism
- Attacks are scripted and injected at known time points
- **Impact**: Real-world attacks are stochastic, adaptive, and may be more subtle
- **Mitigation**: Attack injection includes randomized timing variants; adaptive attacks are Future Work
- **Reviewer criticism expected**: "Scripted attacks don't represent real adversaries"

### 3.2 Single Dataset
- Primary experiments use one dataset (CICIDS2017)
- **Impact**: Results may not generalize across domains (healthcare, vision, NLP)
- **Mitigation**: Dataset selection is justified; cross-domain generalization is Future Work
- **Reviewer criticism expected**: "Single-dataset experiments have limited generalizability"

### 3.3 Statistical Power
- Experiments repeated R=10 times for statistical significance
- **Impact**: With 5 nodes × 10 runs, sample sizes for some analyses are small
- **Mitigation**: Use non-parametric tests (Mann-Whitney U) when normality cannot be assumed; report confidence intervals
- **Reviewer criticism expected**: "Is R=10 sufficient for reliable conclusions?"

### 3.4 Differential Privacy Not Included
- ZT-AI-SDLC does not implement differential privacy
- **Impact**: Model inversion / gradient leakage (T-8) is unaddressed experimentally
- **Rationale**: DP's accuracy-privacy tradeoff would confound the measurement of ZT overhead. DP is orthogonal to ZT and can be layered independently.
- **Reviewer criticism expected**: "Privacy is a critical federated learning concern left unaddressed"

---

## 4. Framework Design Limitations

### 4.1 Overhead of Zero-Trust
- Every verification gate adds latency; cryptographic operations add computational overhead
- **Impact**: ZT overhead may make the framework impractical for latency-sensitive edge applications
- **Mitigation**: Measure and report overhead explicitly; discuss threshold where overhead becomes unacceptable

### 4.2 Cold Start Problem
- New nodes have no trust history — initial trust score is a configurable parameter
- **Impact**: Setting initial trust too high allows attackers easy entry; too low penalizes legitimate new nodes
- **Mitigation**: Parameterize and report sensitivity analysis on initial trust value

### 4.3 Single Point of Failure
- The aggregation server is a centralized trust anchor
- **Impact**: If the aggregation server is compromised, the entire trust model collapses
- **Mitigation**: Acknowledged as architectural limitation; decentralized trust (blockchain-based) is Future Work
- **Reviewer criticism expected**: "Isn't centralized trust antithetical to Zero-Trust philosophy?"

---

## 5. Comparison Baseline Limitations

### 5.1 Baseline Simplicity
- Baseline is standard FedAvg — the simplest federated algorithm
- **Impact**: More sophisticated baselines (FedProx, SCAFFOLD) might narrow the performance gap
- **Mitigation**: FedAvg is the canonical baseline in federated learning literature; additional baselines are Future Work

### 5.2 No DevSecOps Comparison
- The framework is compared against a no-ZT federated pipeline, not against competing ZT approaches
- **Impact**: Cannot claim superiority over alternative ZT implementations
- **Mitigation**: Literature review discusses existing approaches; direct comparison noted as Future Work
- **Reviewer criticism expected**: "How does this compare to [specific existing ZT-FL framework]?"

---

## 6. Scalability Concerns

| Dimension | Current Limit | Bottleneck | Scaling Strategy |
|-----------|--------------|------------|-----------------|
| Nodes | 5-10 | GPU memory for sequential training | Scale to multi-GPU or CPU-only nodes |
| Dataset size | ~1GB | Docker storage per container | Volume mounting with lazy loading |
| Model size | ~50M params | RTX 4000 Ada 20GB VRAM | Gradient compression, model quantization |
| Rounds | 50-100 | Total experiment time | Parallelize across experiments |
| Concurrent attacks | 1-2 attackers | f < n/3 Byzantine bound | Larger topology needed |

---

## 7. Potential Reviewer Criticisms Summary

1. "Docker simulation doesn't represent real edge deployments"
2. "Single GPU creates artificial latency bottleneck"  
3. "5-node topology is too small for meaningful Byzantine guarantees"
4. "Trust score model is simplistic"
5. "Scripted attacks aren't adaptive"
6. "No differential privacy"
7. "Single dataset limits generalizability"
8. "Centralized aggregation server contradicts ZT philosophy"
9. "No comparison with existing ZT-FL approaches"
10. "Overhead may be prohibitive in practice"

Each of these is explicitly acknowledged in the thesis. Honest disclosure of limitations strengthens, rather than weakens, the research contribution.
