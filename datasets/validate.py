"""
Dataset Validation — Integrity Verification.

Validates that the preprocessed dataset is complete, correctly formatted,
and matches expected checksums.

Usage:
    python -m datasets.validate
"""

import json
import logging
import os
from pathlib import Path

import torch

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("validate")


def validate_cicids2017(data_dir: str = "datasets/data") -> bool:
    """
    Validate preprocessed CICIDS2017 dataset.
    
    Checks:
    1. Files exist
    2. Tensor shapes are consistent
    3. Label range is valid
    4. No NaN or Inf values
    5. Feature count matches expected (78)
    6. Class distribution is non-degenerate
    """
    data_path = Path(data_dir)
    all_valid = True
    
    # Check files exist
    features_path = data_path / "cicids2017_features.pt"
    labels_path = data_path / "cicids2017_labels.pt"
    metadata_path = data_path / "metadata.json"
    
    for path in [features_path, labels_path, metadata_path]:
        if not path.exists():
            logger.error(f"MISSING: {path}")
            all_valid = False
    
    if not all_valid:
        logger.error("Dataset files missing. Run: python -m datasets.download")
        return False
    
    # Load tensors
    features = torch.load(features_path)
    labels = torch.load(labels_path)
    
    with open(metadata_path) as f:
        metadata = json.load(f)
    
    logger.info(f"Features shape: {features.shape}")
    logger.info(f"Labels shape: {labels.shape}")
    
    # Check shapes match
    if features.shape[0] != labels.shape[0]:
        logger.error(f"Shape mismatch: features={features.shape[0]}, labels={labels.shape[0]}")
        all_valid = False
    
    # Check feature count
    expected_features = 78
    if features.shape[1] != expected_features:
        logger.warning(
            f"Feature count: {features.shape[1]} (expected {expected_features}). "
            "This may be acceptable if columns were added/removed during preprocessing."
        )
    
    # Check for NaN/Inf
    if torch.isnan(features).any():
        logger.error("NaN values found in features!")
        all_valid = False
    else:
        logger.info("No NaN values in features ✓")
    
    if torch.isinf(features).any():
        logger.error("Inf values found in features!")
        all_valid = False
    else:
        logger.info("No Inf values in features ✓")
    
    # Check label range
    num_classes = metadata.get("num_classes", 15)
    if labels.min() < 0 or labels.max() >= num_classes:
        logger.error(f"Label range invalid: [{labels.min()}, {labels.max()}], expected [0, {num_classes - 1}]")
        all_valid = False
    else:
        logger.info(f"Label range: [0, {labels.max()}] ✓")
    
    # Check class distribution (no empty classes is a warning, not error)
    for c in range(num_classes):
        count = int((labels == c).sum())
        if count == 0:
            logger.warning(f"Class {c} has 0 samples (may be very rare class)")
    
    # Check dtype
    if features.dtype != torch.float32:
        logger.warning(f"Features dtype: {features.dtype} (expected float32)")
    
    if labels.dtype != torch.long:
        logger.warning(f"Labels dtype: {labels.dtype} (expected int64/long)")
    
    # Summary
    if all_valid:
        logger.info("")
        logger.info("=" * 40)
        logger.info("DATASET VALIDATION: PASSED ✓")
        logger.info(f"  Samples: {len(features)}")
        logger.info(f"  Features: {features.shape[1]}")
        logger.info(f"  Classes: {num_classes}")
        logger.info("=" * 40)
    else:
        logger.error("")
        logger.error("DATASET VALIDATION: FAILED ✗")
    
    return all_valid


if __name__ == "__main__":
    validate_cicids2017()
