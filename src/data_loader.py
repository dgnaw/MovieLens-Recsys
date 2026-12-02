"""Shared MovieLens 1M data loader (Phase 0).

Both Track A (D2-D3, D4a) and Track B (D4b, D4c) load raw tables from here
to ensure identical schemas, types, and zero data leakage.
"""

from pathlib import Path
import re
import pandas as pd

from src.config import AGE_MAP, DATA_RAW_DIR, OCCUPATION_MAP


def _extract_release_year(title: str) -> float:
    """Extract 4-digit release year from MovieLens title string like 'Toy Story (1995)'."""
    match = re.search(r"\((\d{4})\)\s*$", str(title))
    return float(match.group(1)) if match else float("nan")


def load_ratings(data_dir: Path = DATA_RAW_DIR) -> pd.DataFrame:
    """Load ratings.dat into a typed DataFrame."""
    path = data_dir / "ratings.dat"
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Run `python scripts/download_data.py` first."
        )
    df = pd.read_csv(
        path,
        sep="::",
        engine="python",
        names=["user_id", "movie_id", "rating", "timestamp"],
        encoding="latin-1",
    )
    df["datetime"] = pd.to_datetime(df["timestamp"], unit="s")
    return df


def load_users(data_dir: Path = DATA_RAW_DIR) -> pd.DataFrame:
    """Load users.dat with readable age group and occupation labels."""
    path = data_dir / "users.dat"
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Run `python scripts/download_data.py` first."
        )
    df = pd.read_csv(
        path,
        sep="::",
        engine="python",
        names=["user_id", "gender", "age_code", "occupation_code", "zip_code"],
        encoding="latin-1",
    )
    df["age_group"] = df["age_code"].map(AGE_MAP)
    df["occupation"] = df["occupation_code"].map(OCCUPATION_MAP)
    return df


def load_movies(data_dir: Path = DATA_RAW_DIR) -> pd.DataFrame:
    """Load movies.dat and extract release year and genre list."""
    path = data_dir / "movies.dat"
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Run `python scripts/download_data.py` first."
        )
    df = pd.read_csv(
        path,
        sep="::",
        engine="python",
        names=["movie_id", "title", "genres"],
        encoding="latin-1",
    )
    df["release_year"] = df["title"].apply(_extract_release_year)
    df["genre_list"] = df["genres"].str.split("|")
    return df


def load_merged_data(data_dir: Path = DATA_RAW_DIR) -> pd.DataFrame:
    """Load and merge ratings, users, and movies without any target-dependent preprocessing."""
    ratings = load_ratings(data_dir)
    users = load_users(data_dir)
    movies = load_movies(data_dir)
    return ratings.merge(users, on="user_id", how="left").merge(
        movies, on="movie_id", how="left"
    )
