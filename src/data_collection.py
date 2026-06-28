"""Data collection and prototype data generation.

This project is structured so real IMDb, TMDB, Google Trends, and public
box-office data can be added later. In the current environment, the default
workflow creates a clearly labeled synthetic prototype dataset.
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd


COUNTRIES = ["India", "USA", "UK", "France", "South Korea", "Japan"]
YEARS = list(range(2015, 2026))
RANDOM_SEED = 42

NOTICE_TEXT = (
    "This project currently uses a clearly labeled prototype dataset because live "
    "public data access may not be available in the coding environment. The code "
    "structure is designed so that real IMDb, TMDB, Google Trends, and box-office "
    "datasets can be added later."
)

COUNTRY_PROFILES = {
    "India": {
        "shortform_start": 18,
        "shortform_growth": 8.0,
        "mass_base": 0.58,
        "story_base": 0.32,
        "market_scale": 1.15,
    },
    "USA": {
        "shortform_start": 22,
        "shortform_growth": 7.2,
        "mass_base": 0.52,
        "story_base": 0.35,
        "market_scale": 1.35,
    },
    "UK": {
        "shortform_start": 20,
        "shortform_growth": 6.4,
        "mass_base": 0.46,
        "story_base": 0.40,
        "market_scale": 0.85,
    },
    "France": {
        "shortform_start": 16,
        "shortform_growth": 5.4,
        "mass_base": 0.39,
        "story_base": 0.49,
        "market_scale": 0.78,
    },
    "South Korea": {
        "shortform_start": 24,
        "shortform_growth": 6.8,
        "mass_base": 0.47,
        "story_base": 0.42,
        "market_scale": 0.92,
    },
    "Japan": {
        "shortform_start": 19,
        "shortform_growth": 5.8,
        "mass_base": 0.43,
        "story_base": 0.44,
        "market_scale": 0.95,
    },
}

SPECTACLE_GENRES = [
    "Action",
    "Adventure",
    "Sci-Fi",
    "Fantasy",
    "Superhero",
    "Thriller",
]
STORY_GENRES = ["Drama", "Romance", "Independent", "Art House", "Historical"]
MIXED_GENRES = ["Comedy", "Animation", "Crime", "Mystery", "Musical"]


def ensure_directories(base_dir: Path) -> None:
    """Create the expected data directories."""

    for relative in ["data/raw", "data/processed", "figures", "reports"]:
        (base_dir / relative).mkdir(parents=True, exist_ok=True)


def write_prototype_notice(base_dir: Path) -> Path:
    """Write the required prototype notice file."""

    notice_path = base_dir / "data" / "raw" / "prototype_dataset_notice.md"
    notice_path.write_text(NOTICE_TEXT + "\n", encoding="utf-8")
    return notice_path


def _bounded_score(value: float) -> float:
    return float(np.clip(value, 0, 100))


def _platform_interest(
    year: int,
    country: str,
    platform: str,
    rng: np.random.Generator,
) -> float:
    """Create a realistic platform interest curve on a 0-100 scale."""

    profile = COUNTRY_PROFILES[country]
    years_since_2015 = year - 2015
    adoption_curve = profile["shortform_start"] + profile["shortform_growth"] * years_since_2015

    platform_offsets = {
        "tiktok_interest": -5 if year < 2018 else 7,
        "instagram_reels_interest": -10 if year < 2020 else 4,
        "youtube_shorts_interest": -12 if year < 2021 else 6,
    }
    noise = rng.normal(0, 4)
    late_launch_penalty = 0
    if platform == "instagram_reels_interest" and year < 2020:
        late_launch_penalty = (2020 - year) * 3
    if platform == "youtube_shorts_interest" and year < 2021:
        late_launch_penalty = (2021 - year) * 3
    if platform == "tiktok_interest" and year < 2018:
        late_launch_penalty = (2018 - year) * 2

    return _bounded_score(adoption_curve + platform_offsets[platform] - late_launch_penalty + noise)


def generate_shortform_interest(
    countries: Iterable[str] = COUNTRIES,
    years: Iterable[int] = YEARS,
    seed: int = RANDOM_SEED,
) -> pd.DataFrame:
    """Generate country-year short-form platform interest scores."""

    rng = np.random.default_rng(seed)
    rows = []
    for country in countries:
        for year in years:
            rows.append(
                {
                    "country": country,
                    "year": year,
                    "tiktok_interest": round(
                        _platform_interest(year, country, "tiktok_interest", rng), 1
                    ),
                    "instagram_reels_interest": round(
                        _platform_interest(year, country, "instagram_reels_interest", rng), 1
                    ),
                    "youtube_shorts_interest": round(
                        _platform_interest(year, country, "youtube_shorts_interest", rng), 1
                    ),
                    "source_label": "synthetic_prototype",
                }
            )
    return pd.DataFrame(rows)


def _choose_genres(movie_type: str, rng: np.random.Generator) -> str:
    if movie_type == "spectacle":
        primary = rng.choice(SPECTACLE_GENRES)
        secondary = rng.choice(SPECTACLE_GENRES + MIXED_GENRES)
    elif movie_type == "story":
        primary = rng.choice(STORY_GENRES)
        secondary = rng.choice(STORY_GENRES + MIXED_GENRES)
    else:
        primary = rng.choice(MIXED_GENRES)
        secondary = rng.choice(SPECTACLE_GENRES + STORY_GENRES + MIXED_GENRES)
    return f"{primary}|{secondary}"


def _movie_type_probability(country: str, year: int, shortform_index: float) -> tuple[float, float]:
    """Return prototype probabilities for spectacle and story-oriented films.

    The synthetic data is intentionally designed with a mild positive association
    between short-form interest and spectacle share so the portfolio can
    demonstrate analysis methods. It is not evidence about the real world.
    """

    profile = COUNTRY_PROFILES[country]
    time_shift = (year - 2015) / 10
    shortform_shift = (shortform_index - 50) / 100
    spectacle_probability = profile["mass_base"] + 0.10 * time_shift + 0.14 * shortform_shift
    story_probability = profile["story_base"] - 0.04 * time_shift - 0.07 * shortform_shift
    spectacle_probability = float(np.clip(spectacle_probability, 0.22, 0.78))
    story_probability = float(np.clip(story_probability, 0.12, 0.62))
    return spectacle_probability, story_probability


def generate_movie_prototype(
    shortform_df: pd.DataFrame,
    movies_per_country_year: int = 12,
    seed: int = RANDOM_SEED,
) -> pd.DataFrame:
    """Generate a movie-level prototype dataset for top country-year releases."""

    rng = np.random.default_rng(seed + 7)
    rows = []
    for _, shortform_row in shortform_df.iterrows():
        country = str(shortform_row["country"])
        year = int(shortform_row["year"])
        shortform_index = float(
            shortform_row[
                ["tiktok_interest", "instagram_reels_interest", "youtube_shorts_interest"]
            ].mean()
        )
        spectacle_probability, story_probability = _movie_type_probability(
            country, year, shortform_index
        )

        for rank in range(1, movies_per_country_year + 1):
            draw = rng.random()
            if draw < spectacle_probability:
                movie_type = "spectacle"
            elif draw < spectacle_probability + story_probability:
                movie_type = "story"
            else:
                movie_type = "mixed"

            is_franchise = bool(rng.random() < (0.72 if movie_type == "spectacle" else 0.15))
            is_sequel = bool(rng.random() < (0.58 if movie_type == "spectacle" else 0.10))
            vfx_heavy = bool(rng.random() < (0.70 if movie_type == "spectacle" else 0.12))

            if movie_type == "spectacle":
                base_budget = rng.normal(120, 35)
                rank_multiplier = max(0.55, 1.15 - rank * 0.035)
                rating_center = 6.8
            elif movie_type == "story":
                base_budget = rng.normal(32, 15)
                rank_multiplier = max(0.45, 0.9 - rank * 0.02)
                rating_center = 7.2
            else:
                base_budget = rng.normal(60, 25)
                rank_multiplier = max(0.50, 1.0 - rank * 0.025)
                rating_center = 6.6

            budget_musd = max(5, base_budget * COUNTRY_PROFILES[country]["market_scale"])
            box_office_musd = max(
                2,
                budget_musd
                * rng.normal(2.4 if movie_type == "spectacle" else 1.8, 0.45)
                * rank_multiplier,
            )
            rating_wave = np.sin((year - 2015) * 0.8 + rank * 1.7 + len(country)) * 0.35
            imdb_rating = float(np.clip(rating_center + rating_wave + (13 - rank) * 0.015, 4.8, 8.8))
            rows.append(
                {
                    "country": country,
                    "year": year,
                    "rank": rank,
                    "movie_id": f"{country[:3].upper().replace(' ', '')}-{year}-{rank:02d}",
                    "title": f"{country} Prototype Top Film {year}-{rank:02d}",
                    "genres": _choose_genres(movie_type, rng),
                    "budget_musd": round(float(budget_musd), 2),
                    "box_office_musd": round(float(box_office_musd), 2),
                    "imdb_rating": round(imdb_rating, 1),
                    "is_franchise": is_franchise,
                    "is_sequel": is_sequel,
                    "vfx_heavy": vfx_heavy,
                    "prototype_movie_type": movie_type,
                    "source_label": "synthetic_prototype",
                }
            )
    return pd.DataFrame(rows)


def create_prototype_datasets(base_dir: Path | str = ".") -> dict[str, Path]:
    """Create all raw prototype files and return their paths."""

    base_path = Path(base_dir)
    ensure_directories(base_path)
    write_prototype_notice(base_path)

    shortform_df = generate_shortform_interest()
    movie_df = generate_movie_prototype(shortform_df)

    shortform_path = base_path / "data" / "raw" / "prototype_shortform_interest.csv"
    movie_path = base_path / "data" / "raw" / "prototype_movies.csv"
    shortform_df.to_csv(shortform_path, index=False)
    movie_df.to_csv(movie_path, index=False)

    return {"shortform": shortform_path, "movies": movie_path}


def main() -> None:
    paths = create_prototype_datasets(Path.cwd())
    for label, path in paths.items():
        print(f"Wrote {label}: {path}")


if __name__ == "__main__":
    main()
