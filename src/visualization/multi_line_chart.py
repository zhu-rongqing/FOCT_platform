"""Multi-series line chart helpers."""

import pandas as pd

from src.visualization.chart_config import LineChartConfig
from src.visualization.line_chart import create_line_chart


def create_multi_line_chart(df: pd.DataFrame, x_column: str, y_columns: list[str], title: str):
    """Create a multi-series line chart."""
    return create_line_chart(
        df,
        LineChartConfig(
            x_column=x_column,
            y_columns=y_columns,
            title=title,
        ),
    )
