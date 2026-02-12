"""
CICIDS2017 Dataset Downloader and Preprocessor.

Downloads the CICIDS2017 dataset from the official UNB source,
preprocesses it into PyTorch tensors, and saves to datasets/data/.

Usage:
    python -m datasets.download
    python -m datasets.download --output_dir datasets/data
"""

import os
import sys
import hashlib
import logging
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import torch

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("dataset_download")

# CICIDS2017 CSV files (after extracting the official ZIP)
CICIDS2017_FILES = [
    "Monday-WorkingHours.pcap_ISCX.csv",
    "Tuesday-WorkingHours.pcap_ISCX.csv",
    "Wednesday-workingHours.pcap_ISCX.csv",
    "Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv",
    "Thursday-WorkingHours-Afternoon-Infilteration.pcap_ISCX.csv",
    "Friday-WorkingHours-Morning.pcap_ISCX.csv",
    "Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv",
    "Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv",
]

# Label mapping for CICIDS2017
LABEL_MAP = {
    "BENIGN": 0,
    "FTP-Patator": 1,
    "SSH-Patator": 2,
    "DoS slowloris": 3,
    "DoS Slowhttptest": 4,
    "DoS Hulk": 5,
    "DoS GoldenEye": 6,
    "Heartbleed": 7,
    "Web Attack - Brute Force": 8,
    "Web Attack - XSS": 9,
    "Web Attack - Sql Injection": 10,
    "Infiltration": 11,
    "Bot": 12,
    "PortScan": 13,
    "DDoS": 14,
}


def download_cicids2017(raw_dir: str):
    """
    Download CICIDS2017 dataset.
    
    NOTE: The official UNB download requires manual access or wget from their server.
    This function provides instructions and checks for pre-downloaded files.
    """
    logger.info("CICIDS2017 Dataset Download")
    logger.info("=" * 60)
    
    raw_path = Path(raw_dir)
    raw_path.mkdir(parents=True, exist_ok=True)
    
    # Check if files already exist
    existing = [f for f in CICIDS2017_FILES if (raw_path / f).exists()]
    if len(existing) == len(CICIDS2017_FILES):
        logger.info("All CICIDS2017 CSV files already present.")
        return True
    
    logger.info(f"Found {len(existing)}/{len(CICIDS2017_FILES)} files.")
    logger.info("")
    logger.info("MANUAL DOWNLOAD REQUIRED:")
    logger.info("  1. Visit: https://www.unb.ca/cic/datasets/ids-2017.html")
    logger.info("  2. Download 'MachineLearningCSV.zip'")
    logger.info(f"  3. Extract CSV files to: {raw_path}")
    logger.info("")
    logger.info("Expected files:")
    for f in CICIDS2017_FILES:
        status = "✓" if f in [os.path.basename(e) for e in existing] else "✗"
        logger.info(f"  {status} {f}")
    
    return len(existing) == len(CICIDS2017_FILES)


def preprocess_cicids2017(raw_dir: str, output_dir: str):
    """
    Preprocess CICIDS2017 CSVs into PyTorch tensors.
    
    Steps:
    1. Load all CSV files
    2. Clean: remove NaN, Inf, duplicate columns
    3. Encode labels
    4. Convert to float32 tensors
    5. Save features and labels separately
    """
    raw_path = Path(raw_dir)
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    logger.info("Loading CICIDS2017 CSV files...")
    
    dfs = []
    for filename in CICIDS2017_FILES:
        filepath = raw_path / filename
        if not filepath.exists():
            logger.error(f"Missing: {filepath}")
            continue
        
        logger.info(f"  Loading {filename}...")
        df = pd.read_csv(filepath, encoding="utf-8", low_memory=False)
        # Strip whitespace from column names
        df.columns = df.columns.str.strip()
        dfs.append(df)
    
    if not dfs:
        logger.error("No CSV files found. Run download first.")
        return False
    
    # Concatenate all files
    data = pd.concat(dfs, ignore_index=True)
    logger.info(f"Total samples: {len(data)}")
    logger.info(f"Columns: {len(data.columns)}")
    
    # Extract labels
    label_col = "Label"
    if label_col not in data.columns:
        # Try alternate column names
        for alt in [" Label", "label", " label"]:
            if alt in data.columns:
                label_col = alt
                break
    
    labels_raw = data[label_col].str.strip()
    
    # Map labels to integers
    labels = labels_raw.map(LABEL_MAP)
    unmapped = labels.isna()
    if unmapped.any():
        unknown_labels = labels_raw[unmapped].unique()
        logger.warning(f"Unmapped labels (dropped): {unknown_labels}")
        data = data[~unmapped]
        labels = labels[~unmapped]
    
    # Drop label column and non-feature columns
    feature_cols = [c for c in data.columns if c.strip() != label_col.strip()]
    features = data[feature_cols]
    
    # Convert to numeric, coerce errors
    features = features.apply(pd.to_numeric, errors="coerce")
    
    # Remove rows with NaN or Inf
    valid_mask = ~(features.isna().any(axis=1) | np.isinf(features.values).any(axis=1))
    features = features[valid_mask]
    labels = labels[valid_mask]
    
    logger.info(f"After cleaning: {len(features)} samples, {len(features.columns)} features")
    
    # Convert to tensors
    features_tensor = torch.tensor(features.values, dtype=torch.float32)
    labels_tensor = torch.tensor(labels.values, dtype=torch.long)
    
    # Save
    torch.save(features_tensor, output_path / "cicids2017_features.pt")
    torch.save(labels_tensor, output_path / "cicids2017_labels.pt")
    
    # Save metadata
    metadata = {
        "dataset": "CICIDS2017",
        "num_samples": len(features_tensor),
        "num_features": features_tensor.shape[1],
        "num_classes": len(LABEL_MAP),
        "label_map": LABEL_MAP,
        "class_distribution": {
            name: int((labels_tensor == idx).sum())
            for name, idx in LABEL_MAP.items()
        },
        "feature_columns": feature_cols[:78],  # Store first 78 feature names
    }
    
    import json
    with open(output_path / "metadata.json", "w") as f:
        json.dump(metadata, f, indent=2)
    
    logger.info(f"Saved to {output_path}/")
    logger.info(f"  Features: {features_tensor.shape}")
    logger.info(f"  Labels: {labels_tensor.shape}")
    logger.info(f"  Classes: {len(LABEL_MAP)}")
    
    # Print class distribution
    logger.info("Class distribution:")
    for name, idx in sorted(LABEL_MAP.items(), key=lambda x: x[1]):
        count = int((labels_tensor == idx).sum())
        pct = count / len(labels_tensor) * 100
        logger.info(f"  [{idx:2d}] {name:30s}: {count:>8d} ({pct:.1f}%)")
    
    return True


def main():
    parser = argparse.ArgumentParser(description="Download and preprocess CICIDS2017")
    parser.add_argument(
        "--raw_dir", default="datasets/raw",
        help="Directory for raw CSV files"
    )
    parser.add_argument(
        "--output_dir", default="datasets/data",
        help="Directory for processed tensors"
    )
    args = parser.parse_args()
    
    # Step 1: Download (or verify)
    available = download_cicids2017(args.raw_dir)
    
    if available:
        # Step 2: Preprocess
        preprocess_cicids2017(args.raw_dir, args.output_dir)
    else:
        logger.info("")
        logger.info("After downloading, run this script again to preprocess.")
        sys.exit(1)


if __name__ == "__main__":
    main()
