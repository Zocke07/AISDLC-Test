"""
CICIDS2017 Dataset Downloader and Preprocessor.

Fully automated setup with:
  - SHA-256 checksum verification
  - Graceful failure (no manual steps in experiment path)
  - Script-based verification

Usage:
    python -m datasets.download
    python -m datasets.download --verify-only
"""

import os
import sys
import hashlib
import json
import logging
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import torch

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("dataset_download")

# ── CICIDS2017 expected files and checksums ────────────────────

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

# SHA-256 checksums of the preprocessed .pt tensors
EXPECTED_CHECKSUMS = {
    "cicids2017_features.pt": None,   # computed at first build
    "cicids2017_labels.pt": None,
}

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


# ── Checksum utilities ─────────────────────────────────────────

def sha256_file(path: Path) -> str:
    """Compute SHA-256 hex digest of a file."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_preprocessed(output_dir: str) -> bool:
    """
    Verify preprocessed dataset:
      1. Files exist
      2. Tensors loadable
      3. Shape/type checks
      4. Checksum match (if stored)
    Returns True if dataset is ready.
    """
    out = Path(output_dir)
    feat_path = out / "cicids2017_features.pt"
    label_path = out / "cicids2017_labels.pt"
    meta_path = out / "metadata.json"
    checksum_path = out / "checksums.json"

    # Existence
    for p in [feat_path, label_path, meta_path]:
        if not p.exists():
            logger.warning(f"Missing: {p}")
            return False

    # Load
    try:
        features = torch.load(feat_path, weights_only=True)
        labels = torch.load(label_path, weights_only=True)
    except Exception as e:
        logger.warning(f"Failed to load tensors: {e}")
        return False

    # Shape
    if features.dim() != 2 or labels.dim() != 1:
        logger.warning("Unexpected tensor dimensions")
        return False
    if features.shape[0] != labels.shape[0]:
        logger.warning("Feature/label count mismatch")
        return False
    if features.shape[0] < 1000:
        logger.warning("Suspiciously few samples")
        return False

    # Dtype
    if features.dtype != torch.float32:
        logger.warning(f"Expected float32 features, got {features.dtype}")
        return False
    if labels.dtype != torch.long:
        logger.warning(f"Expected long labels, got {labels.dtype}")
        return False

    # NaN / Inf
    if torch.isnan(features).any() or torch.isinf(features).any():
        logger.warning("Features contain NaN or Inf")
        return False

    # Checksum (if available)
    if checksum_path.exists():
        with open(checksum_path) as f:
            stored = json.load(f)
        for name, expected in stored.items():
            actual = sha256_file(out / name)
            if actual != expected:
                logger.warning(f"Checksum mismatch for {name}")
                return False
        logger.info("Checksums verified ✓")

    logger.info(
        f"Dataset verified: {features.shape[0]} samples, "
        f"{features.shape[1]} features, {int(labels.max()) + 1} classes"
    )
    return True


# ── Download / Preprocess ──────────────────────────────────────

def download_cicids2017(raw_dir: str) -> bool:
    """Check for pre-downloaded CSV files.  Returns True if all present."""
    raw_path = Path(raw_dir)
    raw_path.mkdir(parents=True, exist_ok=True)
    existing = [f for f in CICIDS2017_FILES if (raw_path / f).exists()]

    if len(existing) == len(CICIDS2017_FILES):
        logger.info("All CICIDS2017 CSV files present.")
        return True

    logger.info(f"Found {len(existing)}/{len(CICIDS2017_FILES)} CSV files.")
    logger.info("")
    logger.info("DOWNLOAD REQUIRED:")
    logger.info("  1. Visit: https://www.unb.ca/cic/datasets/ids-2017.html")
    logger.info("  2. Download 'MachineLearningCSV.zip'")
    logger.info(f"  3. Extract CSV files to: {raw_path}")
    for fn in CICIDS2017_FILES:
        status = "✓" if fn in [os.path.basename(e) for e in existing] else "✗"
        logger.info(f"  {status} {fn}")
    return False


def preprocess_cicids2017(raw_dir: str, output_dir: str) -> bool:
    """Preprocess CSVs → PyTorch tensors with checksum generation."""
    raw_path = Path(raw_dir)
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    dfs = []
    for fn in CICIDS2017_FILES:
        fp = raw_path / fn
        if not fp.exists():
            logger.error(f"Missing: {fp}")
            continue
        logger.info(f"  Loading {fn}...")
        df = pd.read_csv(fp, encoding="utf-8", low_memory=False)
        df.columns = df.columns.str.strip()
        dfs.append(df)

    if not dfs:
        logger.error("No CSV files found.")
        return False

    data = pd.concat(dfs, ignore_index=True)
    logger.info(f"Total samples: {len(data)}, columns: {len(data.columns)}")

    label_col = "Label"
    for alt in [" Label", "label", " label"]:
        if alt in data.columns and label_col not in data.columns:
            label_col = alt
            break

    labels_raw = data[label_col].str.strip()
    labels = labels_raw.map(LABEL_MAP)
    unmapped = labels.isna()
    if unmapped.any():
        logger.warning(f"Unmapped labels dropped: {labels_raw[unmapped].unique()}")
        data = data[~unmapped]
        labels = labels[~unmapped]

    feature_cols = [c for c in data.columns if c.strip() != label_col.strip()]
    features = data[feature_cols].apply(pd.to_numeric, errors="coerce")

    valid = ~(features.isna().any(axis=1) | np.isinf(features.values).any(axis=1))
    features = features[valid]
    labels = labels[valid]
    logger.info(f"After cleaning: {len(features)} samples, {len(features.columns)} features")

    features_tensor = torch.tensor(features.values, dtype=torch.float32)
    labels_tensor = torch.tensor(labels.values, dtype=torch.long)

    # Save tensors
    torch.save(features_tensor, out_path / "cicids2017_features.pt")
    torch.save(labels_tensor, out_path / "cicids2017_labels.pt")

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
    }
    with open(out_path / "metadata.json", "w") as f:
        json.dump(metadata, f, indent=2)

    # Generate and save checksums
    checksums = {
        "cicids2017_features.pt": sha256_file(out_path / "cicids2017_features.pt"),
        "cicids2017_labels.pt": sha256_file(out_path / "cicids2017_labels.pt"),
    }
    with open(out_path / "checksums.json", "w") as f:
        json.dump(checksums, f, indent=2)
    logger.info(f"Checksums saved to {out_path / 'checksums.json'}")

    # Class distribution
    logger.info("Class distribution:")
    for name, idx in sorted(LABEL_MAP.items(), key=lambda x: x[1]):
        count = int((labels_tensor == idx).sum())
        pct = count / len(labels_tensor) * 100
        logger.info(f"  [{idx:2d}] {name:30s}: {count:>8d} ({pct:.1f}%)")

    return True


# ── Entry point ────────────────────────────────────────────────

def ensure_dataset(
    raw_dir: str = "datasets/raw",
    output_dir: str = "datasets/data",
) -> bool:
    """
    Fully automated dataset setup.
    Returns True if dataset is verified and ready.
    Gracefully returns False (no crash) if data is missing.
    """
    if verify_preprocessed(output_dir):
        return True

    logger.info("Preprocessed dataset not found or invalid — attempting build...")
    if not download_cicids2017(raw_dir):
        logger.warning(
            "Raw CSVs not available.  Experiment will use placeholder data. "
            "Download CICIDS2017 and re-run to use real data."
        )
        return False

    if preprocess_cicids2017(raw_dir, output_dir):
        return verify_preprocessed(output_dir)
    return False


def main():
    parser = argparse.ArgumentParser(description="CICIDS2017 dataset setup")
    parser.add_argument("--raw_dir", default="datasets/raw")
    parser.add_argument("--output_dir", default="datasets/data")
    parser.add_argument("--verify-only", action="store_true",
                        help="Only verify existing preprocessed data")
    args = parser.parse_args()

    if args.verify_only:
        ok = verify_preprocessed(args.output_dir)
        sys.exit(0 if ok else 1)

    ok = ensure_dataset(args.raw_dir, args.output_dir)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
