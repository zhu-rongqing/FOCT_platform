"""Path helpers for the FOCT platform."""

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
INTERIM_DATA_DIR = DATA_DIR / "interim"
EXTERNAL_DATA_DIR = DATA_DIR / "external"
EXPERIMENTS_DIR = PROJECT_ROOT / "experiments"
EXPERIMENT_METADATA_DIR = EXPERIMENTS_DIR / "metadata"
EXPERIMENT_RESULTS_DIR = EXPERIMENTS_DIR / "results"
EXPERIMENT_ARTIFACTS_DIR = EXPERIMENTS_DIR / "artifacts"
REPORTS_DIR = PROJECT_ROOT / "reports"
GENERATED_REPORTS_DIR = REPORTS_DIR / "generated"


def ensure_project_dirs() -> None:
    """Create runtime directories required by the app."""
    for directory in [
        RAW_DATA_DIR,
        PROCESSED_DATA_DIR,
        INTERIM_DATA_DIR,
        EXTERNAL_DATA_DIR,
        EXPERIMENT_METADATA_DIR,
        EXPERIMENT_RESULTS_DIR,
        EXPERIMENT_ARTIFACTS_DIR,
        GENERATED_REPORTS_DIR,
    ]:
        directory.mkdir(parents=True, exist_ok=True)


def list_files(directory: Path, suffixes: tuple[str, ...] | None = None) -> list[Path]:
    """Return files in a directory, sorted newest first."""
    if not directory.exists():
        return []

    files = [item for item in directory.iterdir() if item.is_file()]
    if suffixes:
        suffixes = tuple(suffix.lower() for suffix in suffixes)
        files = [item for item in files if item.suffix.lower() in suffixes]

    return sorted(files, key=lambda item: item.stat().st_mtime, reverse=True)


def unique_path(directory: Path, filename: str) -> Path:
    """Return a non-conflicting path for a filename in a directory."""
    directory.mkdir(parents=True, exist_ok=True)
    candidate = directory / filename
    if not candidate.exists():
        return candidate

    stem = candidate.stem
    suffix = candidate.suffix
    index = 1
    while True:
        candidate = directory / f"{stem}_{index}{suffix}"
        if not candidate.exists():
            return candidate
        index += 1
