"""2D line chart creation."""

import pandas as pd
import plotly.express as px

from src.visualization.chart_config import LineChartConfig


def create_line_chart(df: pd.DataFrame, config: LineChartConfig):
    """Create a Plotly 2D line chart from a dataframe."""
    if not config.y_columns:
        raise ValueError("At least one Y column is required.")

    plot_df = df.copy()
    markers = config.show_markers

    if len(config.y_columns) == 1:
        fig = px.line(
            plot_df,
            x=config.x_column,
            y=config.y_columns[0],
            color=config.group_column,
            markers=markers,
            title=config.title,
        )
    else:
        fig = px.line(
            plot_df,
            x=config.x_column,
            y=config.y_columns,
            markers=markers,
            title=config.title,
        )

    fig.update_layout(
        height=560,
        hovermode="x unified",
        margin=dict(l=24, r=24, t=64, b=24),
        legend_title_text="Series",
    )
    return fig
