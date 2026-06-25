"""Model metric calculations."""

import math

import pandas as pd


def regression_metrics(df: pd.DataFrame, actual_col: str, predicted_col: str) -> dict[str, float]:
    """Calculate common regression metrics."""
    actual = pd.to_numeric(df[actual_col], errors="coerce")
    predicted = pd.to_numeric(df[predicted_col], errors="coerce")
    valid = pd.DataFrame({"actual": actual, "predicted": predicted}).dropna()

    if valid.empty:
        return {}

    error = valid["actual"] - valid["predicted"]
    mae = error.abs().mean()
    mse = (error**2).mean()
    rmse = math.sqrt(mse)
    total = ((valid["actual"] - valid["actual"].mean()) ** 2).sum()
    residual = (error**2).sum()
    r2 = 1 - residual / total if total else 0.0

    return {
        "MAE": float(mae),
        "MSE": float(mse),
        "RMSE": float(rmse),
        "R2": float(r2),
    }


def regression_metrics_from_series(actual: pd.Series, predicted: pd.Series) -> dict[str, float]:
    """Calculate common regression metrics from two aligned series."""
    valid = pd.DataFrame(
        {
            "actual": pd.to_numeric(actual, errors="coerce"),
            "predicted": pd.to_numeric(predicted, errors="coerce"),
        }
    ).dropna()

    if valid.empty:
        return {}

    error = valid["actual"] - valid["predicted"]
    mae = error.abs().mean()
    mse = (error**2).mean()
    rmse = math.sqrt(mse)
    total = ((valid["actual"] - valid["actual"].mean()) ** 2).sum()
    residual = (error**2).sum()
    r2 = 1 - residual / total if total else 0.0

    return {
        "MAE": float(mae),
        "MSE": float(mse),
        "RMSE": float(rmse),
        "R2": float(r2),
    }
