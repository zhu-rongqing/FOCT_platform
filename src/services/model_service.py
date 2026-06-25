"""Service layer for model evaluation."""

import pandas as pd

from src.models.metrics import regression_metrics, regression_metrics_from_series


def evaluate_regression(df: pd.DataFrame, actual_col: str, predicted_col: str) -> dict[str, float]:
    """Evaluate regression predictions."""
    return regression_metrics(df, actual_col, predicted_col)


def train_and_evaluate_regressor(
    df: pd.DataFrame,
    algorithm: str,
    feature_cols: list[str],
    target_col: str,
    test_size: float = 0.2,
    random_state: int = 42,
) -> dict[str, object]:
    """Train a regression model and evaluate predictions on a holdout split."""
    if not feature_cols:
        raise ValueError("At least one prediction evidence column is required.")
    if target_col in feature_cols:
        raise ValueError("Target column cannot also be used as prediction evidence.")

    modeling_df = df[feature_cols + [target_col]].copy()
    for column in feature_cols + [target_col]:
        modeling_df[column] = pd.to_numeric(modeling_df[column], errors="coerce")
    modeling_df = modeling_df.dropna()

    if len(modeling_df) < 3:
        raise ValueError("At least three valid rows are required after removing missing values.")

    from sklearn.ensemble import RandomForestRegressor
    from sklearn.model_selection import train_test_split

    x = modeling_df[feature_cols]
    y = modeling_df[target_col]
    adjusted_test_size = test_size if len(modeling_df) >= 5 else 0.34
    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=adjusted_test_size,
        random_state=random_state,
    )

    normalized_algorithm = algorithm.strip().lower()
    if normalized_algorithm == "catboost":
        from catboost import CatBoostRegressor

        model = CatBoostRegressor(
            iterations=300,
            learning_rate=0.05,
            depth=6,
            loss_function="RMSE",
            random_seed=random_state,
            verbose=False,
        )
    elif normalized_algorithm == "random forest":
        model = RandomForestRegressor(
            n_estimators=300,
            random_state=random_state,
            n_jobs=-1,
        )
    else:
        raise ValueError(f"Unsupported algorithm: {algorithm}")

    model.fit(x_train, y_train)
    predicted = model.predict(x_test)
    prediction_df = pd.DataFrame(
        {
            "source_index": y_test.index,
            "actual": y_test.to_numpy(),
            "predicted": predicted,
        }
    )
    metrics = regression_metrics_from_series(prediction_df["actual"], prediction_df["predicted"])

    feature_df = df[feature_cols].copy()
    for column in feature_cols:
        feature_df[column] = pd.to_numeric(feature_df[column], errors="coerce")
    valid_feature_df = feature_df.dropna()

    full_predictions = pd.Series(pd.NA, index=df.index, name="predicted_value", dtype="Float64")
    if not valid_feature_df.empty:
        full_predictions.loc[valid_feature_df.index] = model.predict(valid_feature_df)

    feature_importance = None
    if hasattr(model, "feature_importances_"):
        feature_importance = pd.DataFrame(
            {
                "feature": feature_cols,
                "importance": model.feature_importances_,
            }
        ).sort_values("importance", ascending=False)

    return {
        "metrics": metrics,
        "predictions": prediction_df,
        "full_predictions": full_predictions,
        "feature_importance": feature_importance,
        "valid_rows": len(modeling_df),
        "train_rows": len(x_train),
        "test_rows": len(x_test),
    }
