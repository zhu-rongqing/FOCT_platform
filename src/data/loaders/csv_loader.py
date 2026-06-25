"""CSV loading helpers."""

from pathlib import Path

import pandas as pd


def load_csv(path: Path) -> pd.DataFrame:
    """Load a CSV file with pandas defaults."""
    return pd.read_csv(path)
