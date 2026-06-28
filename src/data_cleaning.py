"""Data loading and cleaning utilities."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


SHORTFORM_COLUMNS = {
    "country",
    "year",
    "tiktok_interest",
    "instagram_reels_interest",
    "youtube_shorts_interest",
    "source_label",
}
MOVIE_COLUMNS = {
    "country",
    "year",
    "rank",
    "movie_id",
    "title",
    "genres",
    "budget_musd",
    "box_office_musd",
    "imdb_rating",
    "is_franchise",
    "is_sequel",
    "vfx_heavy",
    "prototype_movie_type",
    "source_label",
}


def _validate_columns(df: pd.DataFrame, required_columns: set[str], dataset_name: str) -> None:
    missing = required_columns.difference(df.columns)
    if missing:
        missing_display = ", ".join(sorted(missing))
        raise ValueError(f"{dataset_name} is missing required columns: {missing_display}")


def _clean_bool_column(series: pd.Series) -> pd.Series:
    return series.map(
        {
            True: True,
            False: False,
            "True": True,
            "False": False,
            "true": True,
            "false": False,
            1: True,
            0: False,
        }
    ).fillna(False)


def load_raw_data(base_dir: Path | str = ".") -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load raw short-form interest and movie prototype data."""

    base_path = Path(base_dir)
    shortform_path = base_path / "data" / "raw" / "prototype_shortform_interest.csv"
    movie_path = base_path / "data" / "raw" / "prototype_movies.csv"
    if not shortform_path.exists() or not movie_path.exists():
        raise FileNotFoundError(
            "Raw prototype files were not found. Run src/data_collection.py first."
        )

    shortform_df = pd.read_csv(shortform_path)
    movie_df = pd.read_csv(movie_path)
    _validate_columns(shortform_df, SHORTFORM_COLUMNS, "short-form interest data")
    _validate_columns(movie_df, MOVIE_COLUMNS, "movie data")
    return shortform_df, movie_df


def clean_shortform_data(shortform_df: pd.DataFrame) -> pd.DataFrame:
    """Clean country-year platform interest scores."""

    cleaned = shortform_df.copy()
    cleaned["country"] = cleaned["country"].astype(str).str.strip()
    cleaned["year"] = cleaned["year"].astype(int)
    score_columns = [
        "tiktok_interest",
        "instagram_reels_interest",
        "youtube_shorts_interest",
    ]
    for column in score_columns:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce").clip(0, 100)
    cleaned = cleaned.dropna(subset=score_columns)
    return cleaned.sort_values(["country", "year"]).reset_index(drop=True)


def clean_movie_data(movie_df: pd.DataFrame) -> pd.DataFrame:
    """Clean movie-level top-release prototype data."""

    cleaned = movie_df.copy()
    cleaned["country"] = cleaned["country"].astype(str).str.strip()
    cleaned["year"] = cleaned["year"].astype(int)
    cleaned["rank"] = cleaned["rank"].astype(int)
    cleaned["title"] = cleaned["title"].astype(str).str.strip()
    cleaned["genres"] = cleaned["genres"].astype(str).str.strip()

    for column in ["budget_musd", "box_office_musd"]:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce").fillna(0).clip(lower=0)

    cleaned["imdb_rating"] = (
        pd.to_numeric(cleaned["imdb_rating"], errors="coerce").fillna(0).clip(0, 10)
    )

    for column in ["is_franchise", "is_sequel", "vfx_heavy"]:
        cleaned[column] = _clean_bool_column(cleaned[column]).astype(bool)

    return cleaned.sort_values(["country", "year", "rank"]).reset_index(drop=True)


def clean_all(base_dir: Path | str = ".") -> tuple[pd.DataFrame, pd.DataFrame]:
    shortform_df, movie_df = load_raw_data(base_dir)
    return clean_shortform_data(shortform_df), clean_movie_data(movie_df)


def main() -> None:
    shortform_df, movie_df = clean_all(Path.cwd())
    print(f"Clean short-form rows: {len(shortform_df)}")
    print(f"Clean movie rows: {len(movie_df)}")


if __name__ == "__main__":
    main()
