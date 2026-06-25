"""Basic data cleaning operations."""

import pandas as pd


def drop_missing_rows(df: pd.DataFrame) -> pd.DataFrame:
    """Drop rows containing missing values."""
    return df.dropna().reset_index(drop=True)


def fill_missing_values(df: pd.DataFrame, strategy: str = "mean") -> pd.DataFrame:
    """Fill missing values using a simple strategy."""
    cleaned = df.copy()
    numeric_columns = cleaned.select_dtypes(include="number").columns
    non_numeric_columns = cleaned.columns.difference(numeric_columns)

    if strategy == "median":
        cleaned[numeric_columns] = cleaned[numeric_columns].fillna(cleaned[numeric_columns].median())
    elif strategy == "zero":
        cleaned[numeric_columns] = cleaned[numeric_columns].fillna(0)
    else:
        cleaned[numeric_columns] = cleaned[numeric_columns].fillna(cleaned[numeric_columns].mean())

    for column in non_numeric_columns:
        mode = cleaned[column].mode(dropna=True)
        fill_value = mode.iloc[0] if not mode.empty else ""
        cleaned[column] = cleaned[column].fillna(fill_value)

    return cleaned


def select_columns(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Return selected columns in their current order."""
    return df.loc[:, columns].copy()
