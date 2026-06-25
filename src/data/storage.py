"""Dataframe persistence and discovery."""

from pathlib import Path

import pandas as pd

from src.data.loaders.csv_loader import load_csv
from src.data.loaders.excel_loader import load_excel
from src.data.loaders.json_loader import load_json
from src.utils.paths import PROCESSED_DATA_DIR, RAW_DATA_DIR, list_files, unique_path


SUPPORTED_DATA_SUFFIXES = (".csv", ".xlsx", ".xls", ".json")


def save_uploaded_file(uploaded_file, target_dir: Path = RAW_DATA_DIR) -> Path:
    """Persist a Streamlit uploaded file to disk."""
    path = unique_path(target_dir, uploaded_file.name)
    path.write_bytes(uploaded_file.getbuffer())
    return path


def list_data_files(include_processed: bool = True) -> list[Path]:
    """List known data files."""
    files = list_files(RAW_DATA_DIR, SUPPORTED_DATA_SUFFIXES)
    if include_processed:
        files.extend(list_files(PROCESSED_DATA_DIR, SUPPORTED_DATA_SUFFIXES))
    return sorted(files, key=lambda item: item.stat().st_mtime, reverse=True)


def load_dataframe(path: str | Path) -> pd.DataFrame:
    """Load a dataframe based on file extension."""
    path = Path(path)
    suffix = path.suffix.lower()

    if suffix == ".csv":
        return load_csv(path)
    if suffix in {".xlsx", ".xls"}:
        return load_excel(path)
    if suffix == ".json":
        return load_json(path)

    raise ValueError(f"Unsupported data file type: {suffix}")


def save_dataframe(df: pd.DataFrame, name: str, target_dir: Path = PROCESSED_DATA_DIR) -> Path:
    """Save a dataframe as CSV in the processed data folder."""
    filename = name if name.lower().endswith(".csv") else f"{name}.csv"
    path = unique_path(target_dir, filename)
    df.to_csv(path, index=False)
    return path
