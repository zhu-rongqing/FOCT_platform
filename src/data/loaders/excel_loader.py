"""Excel loading helpers."""

from pathlib import Path

import pandas as pd


def load_excel(path: Path, sheet_name: str | int = 0) -> pd.DataFrame:
    """Load an Excel file with pandas."""
    return pd.read_excel(path, sheet_name=sheet_name)
