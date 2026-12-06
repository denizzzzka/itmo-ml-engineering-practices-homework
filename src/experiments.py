from hashlib import sha256
from io import BytesIO
from os import getenv
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
from time import perf_counter

import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

from src.train import PREPARED_DATA_PATH, SEED, split_data

DATA_VERSION = "data-v2"
EXPECTED_SHA256 = "2fde17b52fde86a4f1660a6f1ec638657e0fc6b746e9911d8fe2b72bbe4a2c38"
BASELINE = {
    "n_estimators": 500,
    "max_depth": None,
    "criterion": "absolute_error",
    "random_state": SEED,
}
RUNS = {
    "baseline": {},
    "fewer_trees": {"n_estimators": 10},
    "shallower": {"max_depth": 3},
}


def main() -> None:
    if not PREPARED_DATA_PATH.is_file():
        raise SystemExit("Run uv run --locked dvc pull prepare or dvc repro first.")

    content = PREPARED_DATA_PATH.read_bytes()
    data_hash = sha256(content).hexdigest()
    if data_hash != EXPECTED_SHA256:
        raise SystemExit("The prepared CSV does not match data-v2.")

    data = pd.read_csv(BytesIO(content))
    X_train, X_test, y_train, y_test = split_data(data)
    print(f"Train: {len(X_train)} rows, test: {len(X_test)} rows", flush=True)

    git_commit = check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    git_status = check_output(["git", "status", "--porcelain"], text=True).strip()
    tags = {
        "data_version": DATA_VERSION,
        "data_sha256": data_hash,
        "git_commit": git_commit,
        "git_dirty": str(bool(git_status)).lower(),
    }

    mlflow.set_tracking_uri(getenv("MLFLOW_TRACKING_URI", "http://127.0.0.1:5000"))
    mlflow.set_experiment("wine-quality-hw3")

    for name, overrides in RUNS.items():
        params = BASELINE | overrides
        model = RandomForestRegressor(**params)

        with mlflow.start_run(run_name=name, tags=tags):
            mlflow.log_params(params)
            started = perf_counter()
            model.fit(X_train, y_train)
            fit_seconds = perf_counter() - started

            predictions = model.predict(X_test)
            mae = float(mean_absolute_error(y_test, predictions))
            mlflow.log_metrics({"mae": mae, "fit_seconds": fit_seconds})

            with TemporaryDirectory() as directory:
                model_dir = Path(directory) / "model"
                mlflow.sklearn.save_model(
                    model,
                    str(model_dir),
                    serialization_format="cloudpickle",
                    input_example=X_train.head(3),
                )
                mlflow.log_artifacts(str(model_dir), artifact_path="model")

            print(f"{name}: MAE={mae:.4f}, fit={fit_seconds:.1f}s", flush=True)


if __name__ == "__main__":
    main()
