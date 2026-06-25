"""Data validation helpers."""

import pandas as pd


def summarize_dataframe(df: pd.DataFrame) -> dict[str, object]:
    """Return a compact quality summary for a dataframe."""
    numeric_columns = df.select_dtypes(include="number").columns.tolist()
    datetime_candidates = [
        column
        for column in df.columns
        if any(token in column.lower() for token in ["time", "date", "epoch", "step", "index"])
    ]

    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "missing_cells": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "numeric_columns": numeric_columns,
        "datetime_candidates": datetime_candidates,
        "column_types": {column: str(dtype) for column, dtype in df.dtypes.items()},
        "missing_by_column": df.isna().sum().astype(int).to_dict(),
    }


def line_chart_columns(df: pd.DataFrame) -> tuple[list[str], list[str]]:
    """Suggest X and Y columns for line charts."""
    numeric_columns = df.select_dtypes(include="number").columns.tolist()
    x_columns = df.columns.tolist()
    y_columns = numeric_columns or df.columns.tolist()
    return x_columns, y_columns
