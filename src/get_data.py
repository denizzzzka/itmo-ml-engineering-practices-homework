from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

DATA_URL = (
    "https://archive.ics.uci.edu/ml/machine-learning-databases/"
    "wine-quality/winequality-red.csv"
)
DATA_PATH = Path("data/raw/winequality-red.csv")
EXPECTED_SHA256 = "4a402cf041b025d4566d954c3b9ba8635a3a8a01e039005d97d6a710278cf05e"


def main() -> None:
    print(f"Downloading {DATA_URL}", flush=True)
    try:
        with urlopen(DATA_URL, timeout=30) as response:
            content = response.read()
    except OSError as error:
        raise SystemExit(f"Could not download Wine Quality: {error}") from error

    checksum = sha256(content).hexdigest()
    if checksum != EXPECTED_SHA256:
        raise SystemExit(f"Unexpected Wine Quality file, SHA-256: {checksum}")

    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=DATA_PATH.parent) as temporary_dir:
        downloaded_file = Path(temporary_dir) / DATA_PATH.name
        downloaded_file.write_bytes(content)
        downloaded_file.replace(DATA_PATH)

    print(f"Saved {DATA_PATH} ({len(content)} bytes)")
    print(f"Verified SHA-256: {checksum}")


if __name__ == "__main__":
    main()
