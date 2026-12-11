import pickle
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd
from sklearn.ensemble import RandomForestRegressor

from src.train import ARTIFACTS_DIR, PREPARED_DATA_PATH, split_data

MODEL_PATH = ARTIFACTS_DIR / "pipeline" / "model.pkl"


def main() -> None:
    parser = ArgumentParser(description="Train the Wine Quality pipeline model.")
    parser.add_argument("--n-estimators", type=int, required=True)
    parser.add_argument("--max-depth", type=int, required=True)
    parser.add_argument("--criterion", required=True)
    parser.add_argument("--random-state", type=int, required=True)
    args = parser.parse_args()

    if args.n_estimators < 1 or args.max_depth < 1:
        parser.error("--n-estimators and --max-depth must be positive")

    if not PREPARED_DATA_PATH.is_file():
        raise SystemExit(f"Missing {PREPARED_DATA_PATH}. Run dvc repro prepare first.")

    data = pd.read_csv(PREPARED_DATA_PATH)
    X_train, _, y_train, _ = split_data(data)

    model = RandomForestRegressor(
        n_estimators=args.n_estimators,
        max_depth=args.max_depth,
        criterion=args.criterion,
        random_state=args.random_state,
    )

    print(
        f"Training on {len(X_train)} rows with n_estimators={args.n_estimators}, "
        f"max_depth={args.max_depth}",
        flush=True,
    )

    model.fit(X_train, y_train)

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=MODEL_PATH.parent) as directory:
        temporary_model = Path(directory) / MODEL_PATH.name
        with temporary_model.open("wb") as stream:
            pickle.dump(model, stream)
        temporary_model.replace(MODEL_PATH)
    print(f"Saved {MODEL_PATH}")


if __name__ == "__main__":
    main()
