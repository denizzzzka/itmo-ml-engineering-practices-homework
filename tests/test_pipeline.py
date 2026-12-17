import json
import math
import pickle
import sys

import pandas as pd

from src import evaluate, pipeline_train
from src.train import PREPARED_DATA_PATH, split_data


def test_prepared_data_and_split():

    data = pd.read_csv(PREPARED_DATA_PATH)

    assert data.shape == (6497, 12)
    assert "quality" in data.columns
    assert not data.isna().any().any()

    X_train, X_test, y_train, y_test = split_data(data)

    assert "quality" not in X_train.columns
    assert len(X_train) == len(y_train) == 5213
    assert len(X_test) == len(y_test) == 1284

    train_groups = set(X_train.itertuples(index=False, name=None))
    test_groups = set(X_test.itertuples(index=False, name=None))

    assert train_groups.isdisjoint(test_groups)


def test_train_and_evaluate(tmp_path, monkeypatch):

    sample = pd.read_csv(PREPARED_DATA_PATH).head(80)
    test_data_path = tmp_path / PREPARED_DATA_PATH
    test_data_path.parent.mkdir(parents=True)
    sample.to_csv(test_data_path, index=False)

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "pipeline_train",
            "--n-estimators",
            "3",
            "--max-depth",
            "2",
            "--criterion",
            "absolute_error",
            "--random-state",
            "42",
        ],
    )

    pipeline_train.main()
    evaluate.main()

    with pipeline_train.MODEL_PATH.open("rb") as stream:
        model = pickle.load(stream)
    metrics = json.loads(evaluate.METRICS_PATH.read_text(encoding="utf-8"))

    assert len(model.estimators_) == 3
    assert model.max_depth == 2
    assert math.isfinite(metrics["mae"]) and metrics["mae"] >= 0
    assert metrics["test_rows"] > 0
    assert metrics["train_rows"] + metrics["test_rows"] == len(sample)
