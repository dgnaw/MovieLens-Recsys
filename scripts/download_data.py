"""Download and extract the MovieLens 1M dataset from GroupLens.

Usage:
    python scripts/download_data.py
"""

from pathlib import Path
import sys
import zipfile
import requests

ROOT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT_DIR / "data" / "raw"
TARGET_DIR = RAW_DIR / "ml-1m"
ZIP_PATH = RAW_DIR / "ml-1m.zip"
URL = "https://files.grouplens.org/datasets/movielens/ml-1m.zip"
REQUIRED_FILES = ("ratings.dat", "users.dat", "movies.dat")


def download_movielens_1m() -> None:
    """Download and extract MovieLens 1M if not already present."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    if all((TARGET_DIR / fname).exists() for fname in REQUIRED_FILES):
        print(f"[OK] MovieLens 1M already exists at {TARGET_DIR}")
        return

    print(f"[INFO] Downloading MovieLens 1M from {URL} ...")
    response = requests.get(URL, stream=True, timeout=60)
    response.raise_for_status()

    with open(ZIP_PATH, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)

    print(f"[INFO] Extracting {ZIP_PATH} to {RAW_DIR} ...")
    with zipfile.ZipFile(ZIP_PATH, "r") as zf:
        zf.extractall(RAW_DIR)

    ZIP_PATH.unlink(missing_ok=True)

    missing = [f for f in REQUIRED_FILES if not (TARGET_DIR / f).exists()]
    if missing:
        print(f"[ERROR] Extraction incomplete, missing: {missing}", file=sys.stderr)
        sys.exit(1)

    print(f"[OK] MovieLens 1M ready at {TARGET_DIR}")


if __name__ == "__main__":
    download_movielens_1m()
