"""
ZT-AI-SDLC Trust Store

Persists trust state across rounds with full history for audit and analysis.
"""

import json
import logging
from pathlib import Path
from typing import Dict, Optional
from datetime import datetime

logger = logging.getLogger("zt-ai-sdlc.trust_store")


class TrustStore:
    """
    Persistent trust state storage.
    
    Stores trust scores, history, and audit trail to disk
    for reproducibility and post-experiment analysis.
    """

    def __init__(self, store_path: str = "results/trust_store"):
        self.store_path = Path(store_path)
        self.store_path.mkdir(parents=True, exist_ok=True)
        self.scores_file = self.store_path / "trust_scores.json"
        self.history_file = self.store_path / "trust_history.jsonl"

    def save_scores(self, scores: Dict[str, float], round_number: int):
        """Save current trust scores snapshot."""
        snapshot = {
            "round": round_number,
            "timestamp": datetime.utcnow().isoformat(),
            "scores": scores,
        }

        # Append to scores file (one JSON object per round)
        snapshots_file = self.store_path / "trust_snapshots.jsonl"
        with open(snapshots_file, "a") as f:
            f.write(json.dumps(snapshot) + "\n")

        # Overwrite current scores
        with open(self.scores_file, "w") as f:
            json.dump(scores, f, indent=2)

    def save_event(self, event_data: dict):
        """Append a trust event to the history log."""
        with open(self.history_file, "a") as f:
            f.write(json.dumps(event_data) + "\n")

    def load_scores(self) -> Dict[str, float]:
        """Load current trust scores from disk."""
        if self.scores_file.exists():
            with open(self.scores_file, "r") as f:
                return json.load(f)
        return {}

    def load_history(self, entity_id: Optional[str] = None) -> list:
        """Load trust history, optionally filtered by entity."""
        events = []
        if self.history_file.exists():
            with open(self.history_file, "r") as f:
                for line in f:
                    event = json.loads(line.strip())
                    if entity_id is None or event.get("entity_id") == entity_id:
                        events.append(event)
        return events

    def clear(self):
        """Clear all stored trust data (for new experiment run)."""
        for f in self.store_path.glob("*"):
            f.unlink()
        logger.info(f"Trust store cleared: {self.store_path}")
