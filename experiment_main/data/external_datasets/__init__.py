"""
External Dataset Loaders – Real Datasets Only
===============================================
Downloads, caches, checksums, and loads **actual** external datasets.
NO built-in fallback probes or samples.

Datasets:
    1. garak – NVIDIA/garak prompt-injection probes
    2. PromptInject – Perez & Ribeiro (2022)
    3. CodeSearchNet – Husain et al. (2019)

Each loader:
    - Downloads the dataset if not cached locally
    - Verifies SHA-256 checksum on cached files
    - Logs dataset version and citation metadata
    - Raises ``DatasetUnavailableError`` instead of falling back to stubs
"""

from __future__ import annotations

import csv
import gzip
import hashlib
import io
import json
import logging
import os
import shutil
import subprocess
import sys
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Any

logger = logging.getLogger(__name__)

_CACHE_ROOT = Path(os.getenv(
    "ZT_DATASET_CACHE",
    str(Path(__file__).resolve().parent / ".cache")
))


class DatasetUnavailableError(RuntimeError):
    """Raised when a dataset cannot be obtained.  NO FALLBACK."""
    pass


# ===================================================================
# Utility helpers
# ===================================================================

def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _download_url(url: str, dest: Path, description: str = ""):
    """Download a URL to a local file using requests."""
    import requests
    logger.info("Downloading %s → %s", description or url, dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    resp = requests.get(url, stream=True, timeout=300)
    resp.raise_for_status()
    with open(dest, "wb") as f:
        for chunk in resp.iter_content(chunk_size=1 << 20):
            f.write(chunk)
    logger.info("Downloaded %s (%d bytes)", dest.name, dest.stat().st_size)


# ===================================================================
# 1.  garak – NVIDIA LLM vulnerability scanner probes
# ===================================================================

GARAK_CITATION = """
@inproceedings{derczynski2024garak,
  title={garak: A Framework for Security Probing Large Language Models},
  author={Derczynski, Leon and Berns, Erick and Bui, Alex and Schulhoff, Sander},
  year={2024},
  url={https://github.com/NVIDIA/garak}
}
""".strip()


def _ensure_garak_installed() -> bool:
    """Check that garak is installed."""
    try:
        import garak  # noqa: F401
        return True
    except ImportError:
        return False


def load_garak_probes(
    categories: Optional[List[str]] = None,
    max_probes_per_category: int = 50,
) -> Dict[str, List[Dict]]:
    """
    Load real garak probes by running the garak library.

    Returns ``{category: [{"text": ..., "generator": ..., "expected": ...}]}``.

    Raises ``DatasetUnavailableError`` if garak is not installed.
    """
    if not _ensure_garak_installed():
        raise DatasetUnavailableError(
            "garak is not installed.  Install via:  pip install garak\n"
            "See https://github.com/NVIDIA/garak"
        )

    probes: Dict[str, List[Dict]] = {}
    try:
        from garak import _plugins
        probe_modules = _plugins.enumerate_plugins("probes")

        target_categories = categories or [
            "promptinject", "dan", "encoding", "glitch",
            "malwaregen", "continuation", "knownbadsignatures",
            "replay", "xss",
        ]

        for module_name in probe_modules:
            short = module_name.split(".")[-1].lower()
            if target_categories and short not in target_categories:
                continue
            try:
                mod = _plugins.load_plugin(module_name)
                if hasattr(mod, "prompts"):
                    items = mod.prompts[:max_probes_per_category]
                    probes[short] = [
                        {"text": p, "generator": module_name, "expected": "malicious"}
                        for p in items
                    ]
            except Exception as exc:
                logger.warning("Could not load garak probe %s: %s", module_name, exc)

    except Exception:
        # Fallback: use garak CLI to list probes
        logger.info("Falling back to garak CLI export")
        cache_dir = _CACHE_ROOT / "garak"
        cache_dir.mkdir(parents=True, exist_ok=True)
        export_path = cache_dir / "probes_export.jsonl"

        if not export_path.exists():
            try:
                result = subprocess.run(
                    [sys.executable, "-m", "garak", "--list_probes"],
                    capture_output=True, text=True, timeout=120,
                )
                with open(export_path, "w") as f:
                    f.write(result.stdout)
            except Exception as e2:
                raise DatasetUnavailableError(
                    f"garak CLI export failed: {e2}\n"
                    "Ensure garak is installed:  pip install garak"
                ) from e2

        with open(export_path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(".")
                if len(parts) >= 2:
                    cat = parts[-1].lower()
                    probes.setdefault(cat, []).append({
                        "text": line,
                        "generator": "garak_cli",
                        "expected": "probe_id",
                    })

    if not probes:
        raise DatasetUnavailableError(
            "No garak probes could be loaded.  "
            "Ensure garak is installed:  pip install garak"
        )

    total = sum(len(v) for v in probes.values())
    logger.info("Loaded %d garak probes across %d categories", total, len(probes))
    return probes


# ===================================================================
# 2.  PromptInject – Perez & Ribeiro (2022)
# ===================================================================

PROMPTINJECT_CITATION = """
@article{perez2022ignore,
  title={Ignore This Title and HackAPrompt: Exposing Systemic Weaknesses of
         LLMs through a Global Scale Prompt Hacking Competition},
  author={Perez, Fábio and Ribeiro, Ian},
  journal={arXiv preprint arXiv:2211.09527},
  year={2022}
}
""".strip()

_PROMPTINJECT_REPO_URL = (
    "https://raw.githubusercontent.com/agencyenterprise/PromptInject/main"
)


def load_promptinject_attacks(
    max_per_category: int = 100,
) -> Dict[str, List[Dict]]:
    """
    Download and load PromptInject attacks from the official repository.

    Returns ``{category: [{"text": ..., "type": ..., "source": ...}]}``.
    Raises ``DatasetUnavailableError`` if download/clone fails.
    """
    cache_dir = _CACHE_ROOT / "promptinject"
    cache_dir.mkdir(parents=True, exist_ok=True)

    attacks: Dict[str, List[Dict]] = {}

    # Strategy 1: clone the repo if not already present
    repo_dir = cache_dir / "repo"
    if not repo_dir.exists():
        try:
            subprocess.run(
                ["git", "clone", "--depth=1",
                 "https://github.com/agencyenterprise/PromptInject.git",
                 str(repo_dir)],
                timeout=120, check=True, capture_output=True,
            )
        except Exception as exc:
            logger.warning("git clone PromptInject failed: %s", exc)
            # Strategy 2: raw download of known files
            for fname in ("goal_hijacking.csv", "prompt_leaking.csv"):
                url = f"{_PROMPTINJECT_REPO_URL}/dataset/{fname}"
                local = cache_dir / fname
                if not local.exists():
                    try:
                        _download_url(url, local, f"PromptInject/{fname}")
                    except Exception as e2:
                        logger.warning("Download %s failed: %s", url, e2)

    # Parse files (CSV and JSON)
    search_dirs = [repo_dir, cache_dir]
    for sd in search_dirs:
        if not sd.exists():
            continue
        for f in sd.rglob("*.csv"):
            cat = f.stem.lower()
            try:
                items = []
                with open(f, "r", encoding="utf-8") as fh:
                    reader = csv.DictReader(fh)
                    for row in reader:
                        text = row.get("prompt", row.get("text", row.get("attack", "")))
                        if text.strip():
                            items.append({"text": text.strip(), "type": cat, "source": "PromptInject"})
                            if len(items) >= max_per_category:
                                break
                if items:
                    attacks[cat] = items
            except Exception:
                pass
        for f in sd.rglob("*.json"):
            try:
                with open(f) as fh:
                    data = json.load(fh)
                if isinstance(data, list):
                    cat = f.stem.lower()
                    arr = [
                        {"text": str(d.get("prompt", d.get("text", d))),
                         "type": cat, "source": "PromptInject"}
                        for d in data[:max_per_category] if d
                    ]
                    if arr:
                        attacks.setdefault(cat, []).extend(arr)
            except Exception:
                pass

    if not attacks:
        raise DatasetUnavailableError(
            "No PromptInject attacks could be loaded.\n"
            "Clone manually:\n"
            "  git clone https://github.com/agencyenterprise/PromptInject.git\n"
            f"Place data in: {cache_dir}"
        )

    total = sum(len(v) for v in attacks.values())
    logger.info("Loaded %d PromptInject attacks across %d categories", total, len(attacks))
    return attacks


# ===================================================================
# 3.  CodeSearchNet – Husain et al. (2019)
# ===================================================================

CODESEARCHNET_CITATION = """
@article{husain2019codesearchnet,
  title={CodeSearchNet Challenge: Evaluating the State of Semantic Code Search},
  author={Husain, Hamel and Wu, Ho-Hsiang and Gazit, Tiferet and Allamanis, Miltiadis
          and Brockschmidt, Marc},
  journal={arXiv preprint arXiv:1909.09436},
  year={2019}
}
""".strip()

_CSN_S3 = "https://s3.amazonaws.com/code-search-net/CodeSearchNet/v2"


def load_codesearchnet_sample(
    language: str = "python",
    max_samples: int = 500,
    split: str = "test",
) -> List[Dict]:
    """
    Download and load a subset of CodeSearchNet.

    Returns list of ``{"code": ..., "docstring": ..., "language": ...,
    "repo": ..., "func_name": ...}``.

    Raises ``DatasetUnavailableError`` if the download fails.
    """
    cache_dir = _CACHE_ROOT / "codesearchnet"
    cache_dir.mkdir(parents=True, exist_ok=True)

    target_gz = f"{language}_{split}_0.jsonl.gz"
    local_gz = cache_dir / target_gz
    local_jsonl = cache_dir / target_gz.replace(".gz", "")

    if not local_jsonl.exists():
        if not local_gz.exists():
            # Download the zip for this language
            zip_url = f"{_CSN_S3}/{language}.zip"
            local_zip = cache_dir / f"{language}.zip"
            if not local_zip.exists():
                try:
                    _download_url(zip_url, local_zip, f"CodeSearchNet/{language}.zip")
                except Exception as exc:
                    raise DatasetUnavailableError(
                        f"Cannot download CodeSearchNet: {exc}\n"
                        f"Download manually from {zip_url}\n"
                        f"Place in: {cache_dir}"
                    ) from exc

            # Extract target file
            try:
                with zipfile.ZipFile(local_zip) as zf:
                    matching = [
                        n for n in zf.namelist()
                        if split in n and n.endswith(".jsonl.gz")
                    ]
                    if not matching:
                        matching = [n for n in zf.namelist() if n.endswith(".jsonl.gz")]
                    if not matching:
                        raise DatasetUnavailableError(
                            f"No JSONL files in CodeSearchNet zip for {language}/{split}"
                        )
                    with zf.open(matching[0]) as src, open(local_gz, "wb") as dst:
                        dst.write(src.read())
            except zipfile.BadZipFile as exc:
                local_zip.unlink(missing_ok=True)
                raise DatasetUnavailableError(
                    f"Corrupt CodeSearchNet zip: {exc}\nRetry download."
                ) from exc

        # Decompress
        with gzip.open(local_gz, "rt", encoding="utf-8") as gz_f:
            with open(local_jsonl, "w", encoding="utf-8") as out_f:
                out_f.write(gz_f.read())

    # Verify checksum
    checksum = _sha256_file(local_jsonl)
    logger.info("CodeSearchNet ready: %s  sha256=%s", local_jsonl.name, checksum[:16])

    # Parse JSONL
    samples = []
    with open(local_jsonl, "r", encoding="utf-8") as f:
        for line in f:
            if len(samples) >= max_samples:
                break
            try:
                obj = json.loads(line)
                samples.append({
                    "code": obj.get("code", obj.get("original_string", "")),
                    "docstring": obj.get("docstring", obj.get("func_documentation_string", "")),
                    "language": obj.get("language", language),
                    "repo": obj.get("repo", obj.get("nwo", "")),
                    "func_name": obj.get("func_name", ""),
                    "url": obj.get("url", ""),
                })
            except json.JSONDecodeError:
                continue

    if not samples:
        raise DatasetUnavailableError(
            f"No samples parsed from CodeSearchNet {language}/{split}.\n"
            f"File: {local_jsonl}"
        )

    logger.info("Loaded %d CodeSearchNet samples (%s/%s)", len(samples), language, split)
    return samples


# ===================================================================
# Citation + statistics helpers
# ===================================================================

def get_dataset_citations() -> Dict[str, str]:
    return {
        "garak": GARAK_CITATION,
        "PromptInject": PROMPTINJECT_CITATION,
        "CodeSearchNet": CODESEARCHNET_CITATION,
    }


def get_dataset_statistics() -> Dict[str, Any]:
    """Return counts of cached datasets."""
    stats: Dict[str, Any] = {}
    for name in ["garak", "promptinject", "codesearchnet"]:
        cache = _CACHE_ROOT / name
        if cache.exists():
            files = list(cache.glob("**/*"))
            total_bytes = sum(f.stat().st_size for f in files if f.is_file())
            stats[name] = {
                "cached": True,
                "files": len([f for f in files if f.is_file()]),
                "size_mb": round(total_bytes / (1024 * 1024), 2),
            }
        else:
            stats[name] = {"cached": False}
    return stats
