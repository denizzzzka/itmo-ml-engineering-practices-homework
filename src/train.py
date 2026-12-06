import json
import pickle
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import GroupShuffleSplit

from src.prepare import OUTPUT as PREPARED_DATA_PATH

SEED = 42
ARTIFACTS_DIR = Path("artifacts")


def split_data(
    data: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    features = data.drop(columns="quality")
    target = data["quality"]
    groups = features.groupby(list(features.columns), sort=False).ngroup()
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=SEED)
    train_rows, test_rows = next(splitter.split(features, groups=groups))
    return (
        features.iloc[train_rows],
        features.iloc[test_rows],
        target.iloc[train_rows],
        target.iloc[test_rows],
    )


def main() -> None:
    if not PREPARED_DATA_PATH.is_file():
        raise SystemExit("Run uv run --locked dvc pull prepare or dvc repro first.")

    data = pd.read_csv(PREPARED_DATA_PATH)
    print(f"Training data: {PREPARED_DATA_PATH} ({len(data)} rows)", flush=True)
    X_train, X_test, y_train, y_test = split_data(data)

    model = RandomForestRegressor(
        n_estimators=500, random_state=SEED, criterion="absolute_error"
    )
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    mae = float(mean_absolute_error(y_test, predictions))
    metrics = {
        "mae": mae,
        "train_rows": len(X_train),
        "test_rows": len(X_test),
        "seed": SEED,
    }

    ARTIFACTS_DIR.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=ARTIFACTS_DIR) as temporary_dir:
        model_file = Path(temporary_dir) / "model.pkl"
        metrics_file = Path(temporary_dir) / "metrics.json"
        with model_file.open("wb") as stream:
            pickle.dump(model, stream)
        metrics_file.write_text(
            json.dumps(metrics, indent=2, allow_nan=False) + "\n", encoding="utf-8"
        )
        model_file.replace(ARTIFACTS_DIR / model_file.name)
        metrics_file.replace(ARTIFACTS_DIR / metrics_file.name)

    print(f"Train: {len(X_train)} rows, test: {len(X_test)} rows")
    print(f"Test MAE: {mae:.4f}")
    print("Saved artifacts/model.pkl and artifacts/metrics.json")


if __name__ == "__main__":
    main()
