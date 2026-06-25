"""Service layer for analysis workflows."""

import pandas as pd

from src.analysis.descriptive_stats import numeric_profile
from src.data.preprocessors.validation import line_chart_columns, summarize_dataframe


def data_quality_summary(df: pd.DataFrame) -> dict[str, object]:
    """Return quality summary for a dataframe."""
    return summarize_dataframe(df)


def suggested_chart_columns(df: pd.DataFrame) -> tuple[list[str], list[str]]:
    """Return X/Y suggestions for line charts."""
    return line_chart_columns(df)


def describe_numeric_data(df: pd.DataFrame) -> pd.DataFrame:
    """Return numeric descriptive stats."""
    return numeric_profile(df)
