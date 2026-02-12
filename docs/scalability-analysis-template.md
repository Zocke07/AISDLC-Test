# Scalability Analysis Template

## Current Configuration

| Parameter | Value | Constraint |
|-----------|-------|-----------|
| Edge nodes | 5 | Docker containers on single GPU |
| GPU | RTX 4000 Ada (20GB) | VRAM limit |
| Model size | ~40K parameters (MLP) | Memory per container |
| Dataset | ~2.8M records (CICIDS2017) | Disk + RAM |
| Rounds | 50 | Time constraint |

## VRAM Budget (per container)

| Component | VRAM | Notes |
|-----------|------|-------|
| Model weights | ~0.2 MB | 40K × 4 bytes |
| Optimizer state | ~0.4 MB | SGD momentum |
| Batch (64 × 78) | ~0.02 MB | Negligible |
| PyTorch overhead | ~500 MB | CUDA context |
| **Per-container total** | **~500 MB** | |
| **5 nodes + 1 aggregator** | **~3 GB** | Within 20GB budget |

## Scaling Projections

### Node Count Scaling

| Nodes | VRAM (est.) | Round Time (est.) | Feasible? |
|-------|------------|-------------------|-----------|
| 5 | 3 GB | ~30s | ✓ Current config |
| 10 | 6 GB | ~60s | ✓ Within VRAM |
| 20 | 12 GB | ~120s | ✓ Tight |
| 30 | 18 GB | ~180s | ⚠ Near limit |
| 50 | 30 GB | N/A | ✗ Exceeds 20GB |

### Model Size Scaling

| Model | Parameters | VRAM/node | Max Nodes |
|-------|-----------|----------|----------|
| MLP (78→128→64→15) | 40K | ~500MB | 30+ |
| CNN (small) | 500K | ~600MB | 25+ |
| ResNet-18 | 11M | ~2GB | 8 |
| BERT-base | 110M | ~8GB | 2 |

## Validation Pipeline Scaling

| Gate | Time Complexity | Scales With | Bottleneck? |
|------|----------------|-------------|-------------|
| Gate 1 (Identity) | O(1) | N/A | No |
| Gate 2 (Freshness) | O(1) | N/A | No |
| Gate 3 (Signature) | O(P) | Model params | No |
| Gate 4 (Statistical) | O(P) | Model params | Possible for large models |
| Gate 5 (Consistency) | O(P × H) | Params × history | Yes, for long histories |
| Gate 6 (Poison) | O(P) | Model params | No |

Where P = number of parameters, H = history window size.

## Limitations at Current Scale

1. **5 nodes is minimal** for meaningful Byzantine fault tolerance
   (Krum requires n ≥ 2f + 3 where f = # Byzantine)
2. **Single-GPU simulation** introduces scheduling contention that
   wouldn't exist in real distributed deployment
3. **50 rounds** may be insufficient for convergence with aggressive
   non-IID partitioning (α = 0.1)
4. **10 repetitions** provides 80% power for large effects only

## Recommendations for Future Work

1. **Multi-GPU cluster**: Scale to 20+ nodes with distributed GPUs
2. **Larger models**: Test with CNN/Transformer architectures
3. **Real network deployment**: Replace Docker simulation with actual
   edge devices (Jetson, RPi + GPU)
4. **Longer training**: 100+ rounds for convergence analysis
5. **Cross-dataset validation**: Repeat with NSL-KDD, UNSW-NB15
