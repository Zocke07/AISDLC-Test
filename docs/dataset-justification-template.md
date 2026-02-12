# Dataset Justification: CICIDS2017

## Selection Criteria

| Criterion | Weight | CICIDS2017 | MIMIC-III | CIFAR-10 |
|-----------|--------|-----------|-----------|----------|
| Domain relevance to edge security | High | ★★★★★ | ★★☆☆☆ | ★☆☆☆☆ |
| Public availability (no IRB) | High | ★★★★★ | ★★☆☆☆ | ★★★★★ |
| Multi-class classification | Medium | ★★★★★ (15 classes) | ★★★★☆ | ★★★★★ (10 classes) |
| Dataset size for FL partitioning | Medium | ★★★★★ (~2.8M rows) | ★★★★☆ | ★★★☆☆ (60K) |
| Published benchmarks available | Medium | ★★★★★ (100+ papers) | ★★★★★ | ★★★★★ |
| Realistic threat representation | High | ★★★★★ (real attacks) | ★☆☆☆☆ | ★☆☆☆☆ |
| Feature richness | Low | ★★★★☆ (78 features) | ★★★★★ | ★★☆☆☆ |

**Selected: CICIDS2017** (Score: 33/35)

## Justification

### Why CICIDS2017?

1. **Domain alignment**: Network intrusion detection is a canonical
   use case for federated edge AI. Each edge node monitors local
   network traffic — directly mapping to our federated topology.

2. **Realistic attacks**: Contains real (not simulated) attack traffic
   including DDoS, Brute Force, Web Attacks, Infiltration, and Botnet.
   These attacks map naturally to our STRIDE threat model.

3. **Non-IID distribution**: Different network segments see different
   traffic patterns — the Dirichlet partitioning we use models this
   real-world data heterogeneity.

4. **Size**: ~2.8 million records with 78 features provide sufficient
   data for meaningful partitioning across 5 nodes without each node
   having too little data to train on.

5. **Reproducibility**: Freely downloadable from the University of
   New Brunswick without ethics approval or credentialing.

### Why NOT MIMIC-III?

- Requires PhysioNet credentialing process (weeks to months)
- Healthcare domain is less relevant to edge network security
- Adds ethics/compliance complexity without research benefit

### Why NOT CIFAR-10?

- Image classification domain has no security relevance
- Too small (60K samples) for meaningful FL partitioning
- Would not demonstrate the framework's security application

## Dataset Details

| Property | Value |
|----------|-------|
| Source | University of New Brunswick |
| URL | https://www.unb.ca/cic/datasets/ids-2017.html |
| Year | 2017 |
| Records | ~2,830,743 |
| Features | 78 network flow features |
| Classes | 15 (1 Benign + 14 attack types) |
| Format | CSV (MachineLearningCSV.zip) |
| License | Public research use |

## Class Distribution

| Class | Label | Expected % |
|-------|-------|-----------|
| Benign | 0 | ~80% |
| FTP-Patator | 1 | ~0.3% |
| SSH-Patator | 2 | ~0.2% |
| DoS Slowloris | 3 | ~0.2% |
| DoS Slowhttptest | 4 | ~0.2% |
| DoS Hulk | 5 | ~8% |
| DoS GoldenEye | 6 | ~0.4% |
| Heartbleed | 7 | <0.01% |
| Web Attack — Brute Force | 8 | ~0.05% |
| Web Attack — XSS | 9 | ~0.02% |
| Web Attack — SQL Injection | 10 | <0.01% |
| Infiltration | 11 | ~0.01% |
| Bot | 12 | ~0.07% |
| PortScan | 13 | ~5.6% |
| DDoS | 14 | ~4.5% |

## Known Limitations

1. **Class imbalance**: Benign class dominates (~80%). Addressed via
   stratified Dirichlet partitioning.
2. **Age**: Dataset is from 2017. Modern attacks may differ. However,
   the framework's security properties are architecture-level, not
   dataset-specific.
3. **Single network**: Captured from one simulated enterprise network.
   Real federated deployments would span diverse networks.

## No Synthetic Data Statement

**CRITICAL**: All thesis experimental results use exclusively real
CICIDS2017 data. No synthetic data generation, augmentation, or
simulation is used for any reported metric. The placeholder data
in the codebase exists ONLY for CI/structural testing and is never
used for any published result.
