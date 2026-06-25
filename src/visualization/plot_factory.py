"""Factory functions for visualizations."""

import pandas as pd

from src.visualization.chart_config import LineChartConfig
from src.visualization.line_chart import create_line_chart


def build_line_chart(df: pd.DataFrame, x_column: str, y_columns: list[str], title: str, group_column=None):
    """Build a configured line chart."""
    return create_line_chart(
        df,
        LineChartConfig(
            x_column=x_column,
            y_columns=y_columns,
            title=title,
            group_column=group_column,
        ),
    )
