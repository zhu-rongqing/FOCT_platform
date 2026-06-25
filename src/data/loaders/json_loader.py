"""JSON loading helpers."""

from pathlib import Path

import pandas as pd


def load_json(path: Path) -> pd.DataFrame:
    """Load a JSON file into a dataframe."""
    return pd.read_json(path)
