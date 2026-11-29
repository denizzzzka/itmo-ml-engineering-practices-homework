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


def main() -> None:
    if not PREPARED_DATA_PATH.is_file():
        raise SystemExit("Run uv run --locked dvc pull prepare or dvc repro first.")

    data = pd.read_csv(PREPARED_DATA_PATH)
    print(f"Training data: {PREPARED_DATA_PATH} ({len(data)} rows)", flush=True)
    features = data.drop(columns="quality")
    target = data["quality"]

    # есть одинаковые по признакам, их в одну кучу (тесь/треин)
    groups = features.groupby(list(features.columns), sort=False).ngroup()
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=SEED)
    train_rows, test_rows = next(splitter.split(features, groups=groups))

    model = RandomForestRegressor(
        n_estimators=500, random_state=SEED, criterion="absolute_error"
    )
    model.fit(features.iloc[train_rows], target.iloc[train_rows])
    predictions = model.predict(features.iloc[test_rows])
    mae = float(mean_absolute_error(target.iloc[test_rows], predictions))
    metrics = {
        "mae": mae,
        "train_rows": len(train_rows),
        "test_rows": len(test_rows),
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

    print(f"Train: {len(train_rows)} rows, test: {len(test_rows)} rows")
    print(f"Test MAE: {mae:.4f}")
    print("Saved artifacts/model.pkl and artifacts/metrics.json")


if __name__ == "__main__":
    main()
