"""Small helpers for app-wide status summaries."""

from pathlib import Path

from src.utils.paths import (
    EXPERIMENT_METADATA_DIR,
    GENERATED_REPORTS_DIR,
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    list_files,
)


def get_platform_counts() -> dict[str, int]:
    """Return simple counters for the home page."""
    data_files = list_files(RAW_DATA_DIR) + list_files(PROCESSED_DATA_DIR)
    experiments = list_files(EXPERIMENT_METADATA_DIR, (".json",))
    reports = list_files(GENERATED_REPORTS_DIR, (".html", ".csv", ".xlsx"))
    return {
        "data_files": len(data_files),
        "experiments": len(experiments),
        "reports": len(reports),
    }


def count_files(directory: Path) -> int:
    """Count files under a directory."""
    if not directory.exists():
        return 0

    return sum(1 for item in directory.rglob("*") if item.is_file())
