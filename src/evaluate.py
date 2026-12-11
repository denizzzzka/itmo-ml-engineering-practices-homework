import json
import pickle
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd
from sklearn.metrics import mean_absolute_error

from src.pipeline_train import MODEL_PATH
from src.train import PREPARED_DATA_PATH, SEED, split_data

METRICS_PATH = MODEL_PATH.with_name("metrics.json")


def main() -> None:
    for path in (PREPARED_DATA_PATH, MODEL_PATH):
        if not path.is_file():
            raise SystemExit(f"Missing {path}. Run dvc repro train first.")

    data = pd.read_csv(PREPARED_DATA_PATH)
    X_train, X_test, _, y_test = split_data(data)

    with MODEL_PATH.open("rb") as stream:
        model = pickle.load(stream)

    mae = float(mean_absolute_error(y_test, model.predict(X_test)))
    metrics = {
        "mae": mae,
        "train_rows": len(X_train),
        "test_rows": len(X_test),
        "split_seed": SEED,
    }

    with TemporaryDirectory(dir=METRICS_PATH.parent) as directory:
        temporary_metrics = Path(directory) / METRICS_PATH.name
        temporary_metrics.write_text(
            json.dumps(metrics, indent=2, allow_nan=False) + "\n", encoding="utf-8"
        )
        temporary_metrics.replace(METRICS_PATH)

    print(f"Test MAE: {mae:.4f}. Saved {METRICS_PATH}")


if __name__ == "__main__":
    main()
