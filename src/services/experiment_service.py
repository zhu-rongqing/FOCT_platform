"""Experiment record management."""

import json
from datetime import datetime
from pathlib import Path
from uuid import uuid4

import pandas as pd

from src.utils.paths import EXPERIMENT_METADATA_DIR, list_files


def create_experiment(
    name: str,
    dataset: str | None = None,
    model_name: str | None = None,
    notes: str | None = None,
) -> Path:
    """Create an experiment metadata JSON file."""
    EXPERIMENT_METADATA_DIR.mkdir(parents=True, exist_ok=True)
    experiment_id = f"exp_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid4().hex[:6]}"
    payload = {
        "id": experiment_id,
        "name": name,
        "dataset": dataset,
        "model_name": model_name,
        "notes": notes,
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }
    path = EXPERIMENT_METADATA_DIR / f"{experiment_id}.json"
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def list_experiments() -> list[dict[str, object]]:
    """Load all experiment metadata files."""
    experiments = []
    for path in list_files(EXPERIMENT_METADATA_DIR, (".json",)):
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
            payload["_path"] = str(path)
            experiments.append(payload)
        except json.JSONDecodeError:
            continue
    return experiments


def experiments_dataframe() -> pd.DataFrame:
    """Return experiments as a dataframe."""
    experiments = list_experiments()
    if not experiments:
        return pd.DataFrame(columns=["id", "name", "dataset", "model_name", "created_at", "notes"])
    return pd.DataFrame(experiments)
