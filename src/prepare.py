from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd

RAW_DIR = Path("data/raw")
OUTPUT = Path("data/processed/winequality.csv")
RAW_COLUMNS = (
    "fixed acidity",
    "volatile acidity",
    "citric acid",
    "residual sugar",
    "chlorides",
    "free sulfur dioxide",
    "total sulfur dioxide",
    "density",
    "pH",
    "sulphates",
    "alcohol",
    "quality",
)


def main() -> None:
    raw_files = sorted(RAW_DIR.glob("winequality-*.csv"))
    if not raw_files:
        raise SystemExit("Run uv run --locked dvc repro to prepare the dataset.")

    frames = []
    for path in raw_files:
        frame = pd.read_csv(path, sep=";")
        if tuple(frame.columns) != RAW_COLUMNS:
            raise SystemExit(f"Unexpected Wine Quality columns in {path}")
        frames.append(frame)

    data = pd.concat(frames, ignore_index=True)
    data.columns = [column.lower().replace(" ", "_") for column in RAW_COLUMNS]

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=OUTPUT.parent) as temporary_dir:
        temporary_file = Path(temporary_dir) / OUTPUT.name
        data.to_csv(temporary_file, index=False, lineterminator="\n")
        temporary_file.replace(OUTPUT)

    print(f"Saved {OUTPUT} ({len(data)} rows, {len(raw_files)} source files)")


if __name__ == "__main__":
    main()
