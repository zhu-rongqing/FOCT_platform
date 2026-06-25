"""Chart configuration objects."""

from dataclasses import dataclass


@dataclass(frozen=True)
class LineChartConfig:
    """User-selected settings for a line chart."""

    x_column: str
    y_columns: list[str]
    title: str = "2D Line Chart"
    group_column: str | None = None
    show_markers: bool = False
