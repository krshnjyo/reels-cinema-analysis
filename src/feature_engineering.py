"""Feature engineering for short-form and cinema preference indicators."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


SPECTACLE_TERMS = {"action", "adventure", "sci-fi", "fantasy", "superhero", "thriller"}
BROAD_SPECTACLE_TERMS = SPECTACLE_TERMS.union({"animation", "musical"})
STORY_TERMS = {"drama", "romance", "independent", "art house", "historical"}


def add_short_form_index(shortform_df: pd.DataFrame) -> pd.DataFrame:
    """Create short_form_index as the average platform interest score."""

    engineered = shortform_df.copy()
    platform_columns = [
        "tiktok_interest",
        "instagram_reels_interest",
        "youtube_shorts_interest",
    ]
    engineered["short_form_index"] = engineered[platform_columns].mean(axis=1).round(2)
    return engineered


def _contains_any(genres: str, terms: set[str]) -> bool:
    genre_tokens = {token.strip().lower() for token in str(genres).split("|")}
    return bool(genre_tokens.intersection(terms))


def add_movie_indices(movie_df: pd.DataFrame) -> pd.DataFrame:
    """Score each movie for spectacle and story-driven characteristics."""

    engineered = movie_df.copy()
    high_budget_threshold = engineered["budget_musd"].quantile(0.70)
    low_budget_threshold = engineered["budget_musd"].quantile(0.35)
    high_box_office_threshold = engineered["box_office_musd"].quantile(0.70)

    engineered["has_spectacle_genre"] = engineered["genres"].apply(
        lambda value: _contains_any(value, SPECTACLE_TERMS)
    )
    engineered["has_broad_spectacle_genre"] = engineered["genres"].apply(
        lambda value: _contains_any(value, BROAD_SPECTACLE_TERMS)
    )
    engineered["has_story_genre"] = engineered["genres"].apply(
        lambda value: _contains_any(value, STORY_TERMS)
    )
    engineered["high_budget_commercial"] = engineered["budget_musd"] >= high_budget_threshold
    engineered["high_box_office_commercial"] = (
        engineered["box_office_musd"] >= high_box_office_threshold
    )
    engineered["lower_budget_story_scale"] = engineered["budget_musd"] <= low_budget_threshold

    engineered["spectacle_cinema_index"] = (
        engineered["has_spectacle_genre"].astype(float) * 0.30
        + engineered["is_franchise"].astype(float) * 0.20
        + engineered["is_sequel"].astype(float) * 0.15
        + engineered["vfx_heavy"].astype(float) * 0.20
        + engineered["high_budget_commercial"].astype(float) * 0.15
    )
    engineered["strict_spectacle_index"] = (
        engineered["has_spectacle_genre"].astype(float) * 0.35
        + (engineered["is_franchise"] & engineered["is_sequel"]).astype(float) * 0.25
        + engineered["vfx_heavy"].astype(float) * 0.25
        + engineered["high_budget_commercial"].astype(float) * 0.15
    )
    engineered["broad_spectacle_index"] = (
        engineered["has_broad_spectacle_genre"].astype(float) * 0.25
        + engineered["is_franchise"].astype(float) * 0.15
        + engineered["is_sequel"].astype(float) * 0.10
        + engineered["vfx_heavy"].astype(float) * 0.15
        + engineered["high_budget_commercial"].astype(float) * 0.10
        + engineered["high_box_office_commercial"].astype(float) * 0.15
        + (engineered["imdb_rating"] >= 7.0).astype(float) * 0.10
    )
    engineered["story_driven_index"] = (
        engineered["has_story_genre"].astype(float) * 0.35
        + (~engineered["is_franchise"]).astype(float) * 0.20
        + (~engineered["is_sequel"]).astype(float) * 0.15
        + engineered["lower_budget_story_scale"].astype(float) * 0.10
        + (~engineered["vfx_heavy"]).astype(float) * 0.10
        + (~engineered["has_spectacle_genre"]).astype(float) * 0.10
    )

    for column in [
        "spectacle_cinema_index",
        "strict_spectacle_index",
        "broad_spectacle_index",
        "story_driven_index",
    ]:
        engineered[column] = np.clip(engineered[column], 0, 1).round(3)

    engineered["is_mass_cinema"] = engineered["spectacle_cinema_index"] >= 0.60
    engineered["is_story_driven"] = engineered["story_driven_index"] >= 0.60
    return engineered


def aggregate_country_year(
    shortform_df: pd.DataFrame,
    movie_df: pd.DataFrame,
) -> pd.DataFrame:
    """Build the country-year modeling table."""

    shortform_features = add_short_form_index(shortform_df)
    movie_features = add_movie_indices(movie_df)

    country_year_movies = (
        movie_features.groupby(["country", "year"], as_index=False)
        .agg(
            top_movie_count=("movie_id", "count"),
            spectacle_cinema_index=("spectacle_cinema_index", "mean"),
            strict_spectacle_index=("strict_spectacle_index", "mean"),
            broad_spectacle_index=("broad_spectacle_index", "mean"),
            story_driven_index=("story_driven_index", "mean"),
            mass_cinema_share=("is_mass_cinema", "mean"),
            story_cinema_share=("is_story_driven", "mean"),
            avg_budget_musd=("budget_musd", "mean"),
            avg_box_office_musd=("box_office_musd", "mean"),
        )
        .round(3)
    )

    country_year = shortform_features.merge(country_year_movies, on=["country", "year"], how="inner")
    share_columns = ["mass_cinema_share", "story_cinema_share"]
    country_year[share_columns] = (country_year[share_columns] * 100).round(2)
    country_year["period"] = np.where(country_year["year"] <= 2019, "2015-2019", "2020-2025")
    country_year["dataset_type"] = "synthetic_prototype"
    return country_year.sort_values(["country", "year"]).reset_index(drop=True)


def save_feature_tables(
    shortform_df: pd.DataFrame,
    movie_df: pd.DataFrame,
    base_dir: Path | str = ".",
) -> dict[str, Path]:
    """Create and save engineered movie and country-year feature tables."""

    base_path = Path(base_dir)
    processed_dir = base_path / "data" / "processed"
    processed_dir.mkdir(parents=True, exist_ok=True)

    movie_features = add_movie_indices(movie_df)
    country_year = aggregate_country_year(shortform_df, movie_df)

    movie_feature_path = processed_dir / "movie_features.csv"
    country_year_path = processed_dir / "country_year_features.csv"
    movie_features.to_csv(movie_feature_path, index=False)
    country_year.to_csv(country_year_path, index=False)
    return {"movie_features": movie_feature_path, "country_year_features": country_year_path}
