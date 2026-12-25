"""Offline walkthrough of the BIS architecture. Synthetic data only."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_config(name: str) -> dict:
    return json.loads((ROOT / "config" / f"{name}.json").read_text(encoding="utf-8"))
