import json
import pickle
from hashlib import sha256
from os import getenv
from subprocess import check_output

import mlflow

from src.evaluate import METRICS_PATH
from src.experiments import DATA_VERSION, EXPECTED_SHA256
from src.pipeline_train import MODEL_PATH
from src.train import PREPARED_DATA_PATH


def main() -> None:
    if not getenv("MLFLOW_TRACKING_URI"):
        raise SystemExit("Set MLFLOW_TRACKING_URI before publishing a run.")
    if getenv("GITLAB_CI") and not getenv("MLFLOW_TRACKING_TOKEN"):
        raise SystemExit("Configure MLFLOW_TRACKING_TOKEN in GitLab CI/CD variables.")
    if not all(
        path.is_file() for path in (PREPARED_DATA_PATH, MODEL_PATH, METRICS_PATH)
    ):
        raise SystemExit("Run uv run --locked dvc repro before publishing a run.")

    fingerprint = sha256(PREPARED_DATA_PATH.read_bytes()).hexdigest()
    if fingerprint != EXPECTED_SHA256:
        raise SystemExit(f"The prepared file does not match {DATA_VERSION}.")

    with MODEL_PATH.open("rb") as stream:
        model = pickle.load(stream)

    metrics = json.loads(METRICS_PATH.read_text(encoding="utf-8"))
    model_params = model.get_params()
    params = {
        key: model_params[key]
        for key in ("n_estimators", "max_depth", "criterion", "random_state")
    }

    job_id = getenv("CI_JOB_ID")
    commit = (
        getenv("CI_COMMIT_SHA")
        or check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    )

    mlflow.set_experiment("wine-quality-hw5")
    with mlflow.start_run(run_name=f"smoke-train-{job_id or 'local'}") as run:
        mlflow.log_params(params)
        mlflow.log_metrics(metrics)
        mlflow.set_tags(
            {
                "data_version": DATA_VERSION,
                "data_sha256": fingerprint,
                "git_commit": commit,
            }
        )

        if job_id:
            mlflow.set_tag("gitlab.CI_JOB_ID", job_id)

        mlflow.log_artifact(str(MODEL_PATH))
        mlflow.log_artifact(str(METRICS_PATH))
        print(f"MLflow run ID: {run.info.run_id}")


if __name__ == "__main__":
    main()
