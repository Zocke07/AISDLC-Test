# Dataset Management

Real dataset handling for ZT-AI-SDLC experiments.

## Primary Dataset: CICIDS2017

The **Canadian Institute for Cybersecurity Intrusion Detection Dataset 2017**
(CICIDS2017) is selected as the primary experimental dataset.

### Why CICIDS2017?

1. **Domain relevance**: Network intrusion detection is a canonical use case
   for federated learning at the edge — each edge node monitors local traffic.
2. **Realistic threat model**: Contains real attack traffic (DDoS, Brute Force,
   Web Attack, Infiltration, Botnet, etc.) that maps to our STRIDE threats.
3. **Multi-class**: 15 classes (1 benign + 14 attack types) enable rich analysis.
4. **Adequate size**: ~2.8M records with 78 features — large enough for
   meaningful non-IID partitioning across 5 nodes.
5. **Public availability**: Freely available, no IRB/ethics approval needed.
6. **Widely benchmarked**: Used in 100+ published papers, enabling comparison.

### Source

University of New Brunswick:  
https://www.unb.ca/cic/datasets/ids-2017.html

### Alternative Considered Datasets

| Dataset | Reason Not Selected |
|---------|-------------------|
| MIMIC-III | Requires PhysioNet credentialing; healthcare domain less relevant |
| CIFAR-10 | Image data; not representative of edge security use case |
| Shakespeare (LEAF) | NLP task; too small for meaningful security evaluation |

## Usage

```bash
# Download and preprocess
python -m datasets.download

# Verify integrity
python -m datasets.validate

# Inspect partition statistics
python -m datasets.partition --num_nodes 5 --alpha 0.5 --stats_only
```

## CRITICAL: No Synthetic Data

Per thesis hard constraints, **NO synthetic data** is used for final results.
The placeholder data in `run_experiment.py` exists ONLY for structural
validation and CI testing. All thesis results must use real CICIDS2017 data.
