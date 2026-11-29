from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

SOURCE_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality"
DATA_PATH = Path("data/raw/winequality-red.csv")
WHITE_DATA_PATH = DATA_PATH.with_name("winequality-white.csv")
EXPECTED_SHA256 = {
    DATA_PATH: "4a402cf041b025d4566d954c3b9ba8635a3a8a01e039005d97d6a710278cf05e",
    WHITE_DATA_PATH: "76c3f809815c17c07212622f776311faeb31e87610d52c26d87d6e361b169836",
}


def download(path: Path) -> bytes:
    url = f"{SOURCE_URL}/{path.name}"
    print(f"Downloading {url}", flush=True)
    try:
        with urlopen(url, timeout=30) as response:
            content = response.read()
    except OSError as error:
        raise SystemExit(f"Could not download {path.name}: {error}") from error

    checksum = sha256(content).hexdigest()
    if checksum != EXPECTED_SHA256[path]:
        raise SystemExit(f"Unexpected file {path.name}, SHA-256: {checksum}")
    print(f"Verified SHA-256: {checksum}")
    return content


def main() -> None:
    parser = ArgumentParser(description="Download the Wine Quality dataset from UCI.")
    parser.add_argument("--variant", choices=("red", "red-and-white"), default="red")
    args = parser.parse_args()

    files = [DATA_PATH]
    if args.variant == "red-and-white":
        files.append(WHITE_DATA_PATH)
    downloads = {path: download(path) for path in files}

    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=DATA_PATH.parent) as temporary_dir:
        for path, content in downloads.items():
            downloaded_file = Path(temporary_dir) / path.name
            downloaded_file.write_bytes(content)
            downloaded_file.replace(path)
            print(f"Saved {path} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
