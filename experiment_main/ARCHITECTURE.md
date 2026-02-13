# ZT-AISDLC Architecture

## System Architecture Diagram

```
┌───────────────────────────────────────────────────────────────────────────────────┐
│                          CLOUD CENTRAL NODE                                        │
│                                                                                    │
│  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐   ┌──────────────────┐   │
│  │  PostgreSQL   │   │  OPA Policy  │   │Elasticsearch │   │   Prometheus +   │   │
│  │  15 (zt_meta- │   │  Decision    │   │  8.11 Audit  │   │   Grafana        │   │
│  │  data + trust │   │  Point       │   │  Log Store   │   │   Monitoring     │   │
│  │  _metrics)    │   │  (Rego)      │   │              │   │                  │   │
│  └──────┬───────┘   └──────┬───────┘   └──────┬───────┘   └──────────────────┘   │
│         │                  │                   │                                    │
│  ┌──────┴──────────────────┴───────────────────┴────────────────────────────────┐  │
│  │                      CLOUD API GATEWAY (FastAPI + uvicorn)                    │  │
│  │                                                                               │  │
│  │  ┌─────────────┐  ┌──────────────┐  ┌──────────────┐  ┌─────────────────┐   │  │
│  │  │ JWT Auth    │  │ Bayesian     │  │ Adaptive     │  │ OWASP LLM       │   │  │
│  │  │ Provider    │  │ Trust Engine │  │ Rate Limiter │  │ Input Sanitiser │   │  │
│  │  │ (RS256/     │  │ Beta(α,β)    │  │ (Trust-      │  │ (Compiled       │   │  │
│  │  │  EdDSA)     │  │ MAP estimate │  │  Adaptive)   │  │  Regex Patterns)│   │  │
│  │  └─────────────┘  └──────────────┘  └──────────────┘  └─────────────────┘   │  │
│  │                                                                               │  │
│  │  ┌─────────────┐  ┌──────────────┐  ┌──────────────┐  ┌─────────────────┐   │  │
│  │  │ Hash-Chain  │  │ Ed25519      │  │ Artifact     │  │ Federated       │   │  │
│  │  │ Audit Log   │  │ Crypto       │  │ Registry     │  │ Aggregation     │   │  │
│  │  │ (Tamper-    │  │ Verifier     │  │ (Central     │  │ Server          │   │  │
│  │  │  Evident)   │  │ (Signatures) │  │  Store)      │  │ (FedAvg)        │   │  │
│  │  └─────────────┘  └──────────────┘  └──────────────┘  └─────────────────┘   │  │
│  └──────────────────────────────────────────────────────────────────────────────┘  │
│                           ▲            ▲            ▲                               │
└───────────────────────────┼────────────┼────────────┼──────────────────────────────┘
                            │            │            │
                    ┌───────┴────────────┴────────────┴──────────┐
                    │          Docker Bridge Network               │
                    │          zt-network (172.28.0.0/16)          │
                    │                                              │
                    │  tc-based latency injection per edge node    │
                    │  (LAN 2ms → Satellite 600ms profiles)       │
                    └───┬─────────────┬─────────────┬─────────────┘
                        │             │             │
         ┌──────────────┴──┐  ┌──────┴──────────┐  ┌──┴──────────────┐
         │  EDGE NODE 1    │  │  EDGE NODE 2    │  │  EDGE NODE 3    │
         │  (High Resource)│  │ (Medium Resource)│  │ (Low Resource)  │
         │                 │  │                  │  │                 │
         │ ┌─────────────┐ │  │ ┌──────────────┐ │  │ ┌────────────┐ │
         │ │ Edge Gateway │ │  │ │ Edge Gateway  │ │  │ │Edge Gateway│ │
         │ │ + Trust Eng. │ │  │ │ + Trust Eng.  │ │  │ │+ Trust Eng.│ │
         │ │ + JWT Auth   │ │  │ │ + JWT Auth    │ │  │ │+ JWT Auth  │ │
         │ └──────┬──────┘ │  │ └──────┬───────┘ │  │ └─────┬──────┘ │
         │        │        │  │        │         │  │       │        │
         │ ┌──────┴──────┐ │  │ ┌──────┴───────┐ │  │ ┌─────┴──────┐ │
         │ │ Ollama      │ │  │ │ Ollama       │ │  │ │ Ollama     │ │
         │ │ phi3:mini   │ │  │ │ codellama:7b │ │  │ │ tinyllama  │ │
         │ │ (GPU,8GB)   │ │  │ │ (GPU,4GB)    │ │  │ │ (CPU,1GB)  │ │
         │ └─────────────┘ │  │ └──────────────┘ │  │ └────────────┘ │
         │                 │  │                  │  │                │
         │ ┌─────────────┐ │  │ ┌──────────────┐ │  │ ┌────────────┐ │
         │ │ FL Client   │ │  │ │ FL Client    │ │  │ │ FL Client  │ │
         │ │ (Local      │ │  │ │ (Local       │ │  │ │ (Local     │ │
         │ │  Training)  │ │  │ │  Training)   │ │  │ │  Training) │ │
         │ └─────────────┘ │  │ └──────────────┘ │  │ └────────────┘ │
         └─────────────────┘  └──────────────────┘  └────────────────┘
              :8001                  :8002                 :8003
```

## Trust Evaluation Flow

```
    Request arrives at Edge Gateway
              │
              ▼
    ┌─────────────────────┐
    │ 1. JWT Validation   │──── Invalid ───→ HTTP 401
    │    (RS256 / EdDSA)  │
    └─────────┬───────────┘
              │ Valid
              ▼
    ┌─────────────────────┐
    │ 2. Rate Limiter     │──── Exceeded ──→ HTTP 429
    │    (Trust-Adaptive) │     (5-300 RPM)
    └─────────┬───────────┘
              │ Allowed
              ▼
    ┌─────────────────────┐
    │ 3. Input Sanitiser  │──── Risk > 0.8 → HTTP 400
    │    (OWASP LLM T10)  │
    └─────────┬───────────┘
              │ Clean
              ▼
    ┌─────────────────────┐
    │ 4. Trust Engine     │
    │    Beta(α,β) MAP    │
    │    + Temporal Decay  │
    │    + Frequency Check │──── Quarantined → HTTP 403
    │    + Integrity Check │     (score < 0.15)
    │    + Denial Ratio    │
    └─────────┬───────────┘
              │ score ≥ threshold
              ▼
    ┌─────────────────────┐
    │ 5. OPA Policy       │──── Deny ──────→ HTTP 403
    │    Decision Point   │
    └─────────┬───────────┘
              │ Allow
              ▼
    ┌─────────────────────┐
    │ 6. LLM Inference    │
    │    (Ollama local)   │
    └─────────┬───────────┘
              │
              ▼
    ┌─────────────────────┐
    │ 7. Ed25519 Sign     │
    │    + Hash-Chain Log  │
    └─────────┬───────────┘
              │
              ▼
       Response to client
```

## Federated Learning Architecture

```
    ┌─────────────────────────────────────────────┐
    │        FL Aggregation Server (Cloud)          │
    │                                               │
    │  1. Collect signed model updates              │
    │  2. Verify Ed25519 signatures                 │
    │  3. Detect Byzantine updates (z-score)        │
    │  4. Weighted FedAvg aggregation               │
    │  5. Apply Gaussian DP noise (ε-DP)            │
    │  6. Broadcast global model                    │
    └──────────┬──────────┬──────────┬─────────────┘
               │          │          │
     ┌─────────┴──┐  ┌───┴───────┐  ┌──┴──────────┐
     │ FL Client 1│  │FL Client 2│  │ FL Client 3 │
     │            │  │           │  │             │
     │ Local data │  │ Local data│  │ Local data  │
     │ Local train│  │ Local trn │  │ Local train │
     │ Sign update│  │ Sign updt │  │ Sign update │
     └────────────┘  └───────────┘  └─────────────┘

    Models: CodeClassifier (1D CNN, <500K params)
            ThreatDetector (BiLSTM, 10 OWASP classes)
```

## Experiment Design

| Experiment | Measures | ZT-AISDLC vs | Sample Size |
|------------|----------|---------------|-------------|
| **A** | Latency overhead (ms) | Baseline A: No security | n=500 |
| | | Baseline B: Static RBAC | |
| | | Baseline C: Rate-limited GW | |
| **B** | Integrity detection (F1) | Simple SHA-256 hash | n=500 |
| | | CRC32 checksum | |
| **C** | Threat detection (F1) | garak probes baseline | n=500 |
| | | Static regex filter | |

### Statistical Tests Applied
- **Normality**: Shapiro-Wilk (determines parametric vs non-parametric)
- **Paired comparison**: Wilcoxon signed-rank
- **Independent comparison**: Mann-Whitney U
- **Binary outcomes**: McNemar's test
- **Effect size**: Cohen's d with interpretation
- **Multiple comparisons**: Holm-Bonferroni step-down
- **Power analysis**: 80% power at medium effect (d=0.5) → n≥128
