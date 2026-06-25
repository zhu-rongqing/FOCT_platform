"""Service layer for data files."""

from pathlib import Path

import pandas as pd

from src.data.storage import list_data_files, load_dataframe, save_dataframe, save_uploaded_file


def persist_upload(uploaded_file) -> Path:
    """Save a Streamlit uploaded file."""
    return save_uploaded_file(uploaded_file)


def available_data_files() -> list[Path]:
    """Return data files known to the platform."""
    return list_data_files()


def read_data_file(path: str | Path) -> pd.DataFrame:
    """Read a file into a dataframe."""
    return load_dataframe(path)


def persist_processed_data(df: pd.DataFrame, name: str) -> Path:
    """Save a processed dataframe."""
    return save_dataframe(df, name)
