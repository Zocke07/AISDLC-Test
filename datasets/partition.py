"""
Dataset Partitioning for Federated Learning.

Implements Dirichlet-based non-IID partitioning of CICIDS2017 dataset
across N edge nodes.

Usage:
    python -m datasets.partition --num_nodes 5 --alpha 0.5
    python -m datasets.partition --num_nodes 5 --alpha 0.5 --stats_only
"""

import argparse
import json
import logging
import os
from pathlib import Path

import numpy as np
import torch

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("partition")


def dirichlet_partition(
    labels: torch.Tensor,
    num_partitions: int,
    alpha: float,
    seed: int = 42
) -> list:
    """
    Partition indices using Dirichlet distribution.
    
    Args:
        labels: Integer class labels
        num_partitions: Number of partitions (= number of federated nodes)
        alpha: Dirichlet concentration parameter
            - alpha → 0: Highly non-IID (each node gets mostly 1 class)
            - alpha → ∞: IID (uniform distribution across nodes)
            - alpha = 0.5: Moderate non-IID (recommended for experiments)
        seed: Random seed
    
    Returns:
        List of index arrays, one per partition
    """
    np.random.seed(seed)
    
    num_classes = int(labels.max()) + 1
    class_indices = {
        c: torch.where(labels == c)[0].numpy()
        for c in range(num_classes)
    }
    
    partitions = [[] for _ in range(num_partitions)]
    
    for c, c_idx in class_indices.items():
        np.random.shuffle(c_idx)
        
        # Draw from Dirichlet
        proportions = np.random.dirichlet([alpha] * num_partitions)
        
        # Convert proportions to counts
        counts = (proportions * len(c_idx)).astype(int)
        # Distribute remainders
        remainder = len(c_idx) - counts.sum()
        for i in range(remainder):
            counts[i % num_partitions] += 1
        
        # Assign indices
        start = 0
        for i in range(num_partitions):
            end = start + counts[i]
            partitions[i].extend(c_idx[start:end].tolist())
            start = end
    
    return [np.array(p) for p in partitions]


def compute_partition_stats(
    labels: torch.Tensor,
    partitions: list,
    label_map: dict = None
) -> dict:
    """Compute statistics for each partition."""
    num_classes = int(labels.max()) + 1
    stats = {"num_partitions": len(partitions), "partitions": []}
    
    for i, part_idx in enumerate(partitions):
        part_labels = labels[part_idx]
        dist = {}
        for c in range(num_classes):
            count = int((part_labels == c).sum())
            dist[str(c)] = count
        
        total = len(part_idx)
        # Compute label entropy as non-IID measure
        probs = np.array(list(dist.values())) / total
        probs = probs[probs > 0]
        entropy = -np.sum(probs * np.log2(probs))
        max_entropy = np.log2(num_classes)
        
        stats["partitions"].append({
            "partition": i,
            "num_samples": total,
            "class_distribution": dist,
            "entropy": float(entropy),
            "max_entropy": float(max_entropy),
            "iid_score": float(entropy / max_entropy)  # 1.0 = fully IID
        })
    
    return stats


def main():
    parser = argparse.ArgumentParser(description="Partition CICIDS2017 for FL")
    parser.add_argument("--num_nodes", type=int, default=5)
    parser.add_argument("--alpha", type=float, default=0.5)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--data_dir", default="datasets/data")
    parser.add_argument("--stats_only", action="store_true")
    args = parser.parse_args()
    
    data_dir = Path(args.data_dir)
    labels_path = data_dir / "cicids2017_labels.pt"
    
    if not labels_path.exists():
        logger.error(f"Labels not found: {labels_path}. Run download first.")
        return
    
    labels = torch.load(labels_path)
    logger.info(f"Loaded {len(labels)} labels, {int(labels.max()) + 1} classes")
    
    # Partition
    partitions = dirichlet_partition(
        labels, args.num_nodes, args.alpha, args.seed
    )
    
    # Stats
    stats = compute_partition_stats(labels, partitions)
    
    logger.info(f"\nPartition Statistics (alpha={args.alpha}):")
    for p in stats["partitions"]:
        logger.info(
            f"  Node {p['partition']}: {p['num_samples']} samples, "
            f"IID score: {p['iid_score']:.3f}"
        )
    
    if not args.stats_only:
        # Save partitions
        output_path = data_dir / f"partitions_n{args.num_nodes}_a{args.alpha}.pt"
        torch.save(partitions, output_path)
        logger.info(f"Saved partitions to {output_path}")
        
        # Save stats
        stats_path = data_dir / f"partition_stats_n{args.num_nodes}_a{args.alpha}.json"
        with open(stats_path, "w") as f:
            json.dump(stats, f, indent=2)


if __name__ == "__main__":
    main()
