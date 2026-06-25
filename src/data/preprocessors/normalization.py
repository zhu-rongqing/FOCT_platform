"""Normalization helpers."""

import pandas as pd


def min_max_normalize(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Apply min-max normalization to selected numeric columns."""
    normalized = df.copy()
    for column in columns:
        col_min = normalized[column].min()
        col_max = normalized[column].max()
        if col_max == col_min:
            normalized[column] = 0
        else:
            normalized[column] = (normalized[column] - col_min) / (col_max - col_min)
    return normalized


def z_score_normalize(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Apply z-score normalization to selected numeric columns."""
    normalized = df.copy()
    for column in columns:
        std = normalized[column].std()
        if std == 0:
            normalized[column] = 0
        else:
            normalized[column] = (normalized[column] - normalized[column].mean()) / std
    return normalized
