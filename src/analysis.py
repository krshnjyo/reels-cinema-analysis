"""End-to-end analysis workflow for the reels cinema portfolio project."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from data_collection import create_prototype_datasets
from data_cleaning import clean_all
from feature_engineering import save_feature_tables
from visualization import create_all_figures


SENSITIVITY_INDEX_COLUMNS = [
    ("baseline_spectacle_index", "spectacle_cinema_index"),
    ("strict_spectacle_index", "strict_spectacle_index"),
    ("broad_spectacle_index", "broad_spectacle_index"),
]


def descriptive_statistics(country_year: pd.DataFrame) -> pd.DataFrame:
    metrics = [
        "short_form_index",
        "spectacle_cinema_index",
        "strict_spectacle_index",
        "broad_spectacle_index",
        "story_driven_index",
        "mass_cinema_share",
        "story_cinema_share",
    ]
    return country_year[metrics].describe().round(3)


def country_comparison(country_year: pd.DataFrame) -> pd.DataFrame:
    return (
        country_year.groupby("country", as_index=False)
        .agg(
            avg_short_form_index=("short_form_index", "mean"),
            avg_spectacle_cinema_index=("spectacle_cinema_index", "mean"),
            avg_story_driven_index=("story_driven_index", "mean"),
            avg_mass_cinema_share=("mass_cinema_share", "mean"),
            avg_story_cinema_share=("story_cinema_share", "mean"),
        )
        .round(3)
        .sort_values("avg_mass_cinema_share", ascending=False)
    )


def yearly_trends(country_year: pd.DataFrame) -> pd.DataFrame:
    return (
        country_year.groupby("year", as_index=False)
        .agg(
            avg_short_form_index=("short_form_index", "mean"),
            avg_spectacle_cinema_index=("spectacle_cinema_index", "mean"),
            avg_mass_cinema_share=("mass_cinema_share", "mean"),
            avg_story_cinema_share=("story_cinema_share", "mean"),
        )
        .round(3)
    )


def pre_post_comparison(country_year: pd.DataFrame) -> pd.DataFrame:
    return (
        country_year.groupby(["country", "period"], as_index=False)
        .agg(
            avg_short_form_index=("short_form_index", "mean"),
            avg_spectacle_cinema_index=("spectacle_cinema_index", "mean"),
            avg_mass_cinema_share=("mass_cinema_share", "mean"),
            avg_story_cinema_share=("story_cinema_share", "mean"),
        )
        .round(3)
    )


def correlation_analysis(country_year: pd.DataFrame) -> pd.DataFrame:
    numeric_columns = [
        "short_form_index",
        "spectacle_cinema_index",
        "strict_spectacle_index",
        "broad_spectacle_index",
        "story_driven_index",
        "mass_cinema_share",
        "story_cinema_share",
        "avg_budget_musd",
        "avg_box_office_musd",
    ]
    return country_year[numeric_columns].corr().round(3)


def simple_regression(country_year: pd.DataFrame) -> dict[str, float | str]:
    """Run a simple linear regression with a NumPy fallback.

    The model is descriptive only: it estimates an association in the prototype
    dataset and should not be interpreted causally.
    """

    x = country_year[["short_form_index"]].to_numpy()
    y = country_year["spectacle_cinema_index"].to_numpy()
    try:
        from sklearn.linear_model import LinearRegression
        from sklearn.metrics import r2_score

        model = LinearRegression()
        model.fit(x, y)
        predictions = model.predict(x)
        return {
            "method": "sklearn LinearRegression",
            "intercept": round(float(model.intercept_), 4),
            "slope_short_form_index": round(float(model.coef_[0]), 4),
            "r_squared": round(float(r2_score(y, predictions)), 4),
        }
    except Exception:
        slope, intercept = np.polyfit(country_year["short_form_index"], y, deg=1)
        predictions = intercept + slope * country_year["short_form_index"].to_numpy()
        ss_res = float(np.sum((y - predictions) ** 2))
        ss_tot = float(np.sum((y - np.mean(y)) ** 2))
        r_squared = 1 - ss_res / ss_tot if ss_tot else 0.0
        return {
            "method": "numpy polyfit fallback",
            "intercept": round(float(intercept), 4),
            "slope_short_form_index": round(float(slope), 4),
            "r_squared": round(float(r_squared), 4),
        }


def cluster_countries(country_year: pd.DataFrame) -> pd.DataFrame:
    """Cluster countries by their average preference pattern."""

    country_features = country_comparison(country_year).copy()
    feature_columns = [
        "avg_short_form_index",
        "avg_spectacle_cinema_index",
        "avg_story_driven_index",
        "avg_mass_cinema_share",
        "avg_story_cinema_share",
    ]
    try:
        from sklearn.cluster import KMeans
        from sklearn.preprocessing import StandardScaler

        scaled = StandardScaler().fit_transform(country_features[feature_columns])
        model = KMeans(n_clusters=3, random_state=42, n_init=10)
        country_features["cluster"] = model.fit_predict(scaled) + 1
    except Exception:
        country_features["cluster"] = pd.qcut(
            country_features["avg_mass_cinema_share"].rank(method="first"),
            q=3,
            labels=[1, 2, 3],
        ).astype(int)
    return country_features[["country", "cluster", *feature_columns]]


def sensitivity_analysis(country_year: pd.DataFrame) -> pd.DataFrame:
    """Compare how alternate spectacle definitions affect the main correlation."""

    rows = []
    for method_name, column in SENSITIVITY_INDEX_COLUMNS:
        correlation = country_year["short_form_index"].corr(country_year[column])
        rows.append(
            {
                "scoring_method": method_name,
                "index_column": column,
                "correlation_with_short_form_index": round(float(correlation), 4),
                "average_index_value": round(float(country_year[column].mean()), 4),
                "minimum_index_value": round(float(country_year[column].min()), 4),
                "maximum_index_value": round(float(country_year[column].max()), 4),
                "interpretation_note": (
                    "Prototype-only association; not evidence of causation or real market behavior."
                ),
            }
        )
    return pd.DataFrame(rows)


def save_analysis_outputs(country_year: pd.DataFrame, base_dir: Path | str = ".") -> dict[str, Path]:
    base_path = Path(base_dir)
    processed_dir = base_path / "data" / "processed"
    processed_dir.mkdir(parents=True, exist_ok=True)

    tables = {
        "descriptive_statistics": descriptive_statistics(country_year),
        "country_comparison": country_comparison(country_year),
        "yearly_trends": yearly_trends(country_year),
        "pre_post_comparison": pre_post_comparison(country_year),
        "correlation_matrix": correlation_analysis(country_year),
        "country_clusters": cluster_countries(country_year),
        "sensitivity_analysis": sensitivity_analysis(country_year),
    }
    paths: dict[str, Path] = {}
    for name, table in tables.items():
        path = processed_dir / f"{name}.csv"
        keep_index = name in {"descriptive_statistics", "correlation_matrix"}
        table.to_csv(path, index=keep_index)
        paths[name] = path

    regression = simple_regression(country_year)
    main_correlation = float(
        country_year["short_form_index"].corr(country_year["spectacle_cinema_index"])
    )
    sensitivity = sensitivity_analysis(country_year)
    india_rows = country_year[country_year["country"] == "India"]
    summary = {
        "dataset_type": "synthetic_prototype",
        "countries": sorted(country_year["country"].unique().tolist()),
        "years": [int(country_year["year"].min()), int(country_year["year"].max())],
        "row_count": int(len(country_year)),
        "shortform_spectacle_correlation": round(main_correlation, 4),
        "sensitivity_correlations": dict(
            zip(
                sensitivity["scoring_method"],
                sensitivity["correlation_with_short_form_index"],
            )
        ),
        "regression": regression,
        "highest_avg_mass_share_country": str(
            country_comparison(country_year).iloc[0]["country"]
        ),
        "highest_avg_story_share_country": str(
            country_comparison(country_year)
            .sort_values("avg_story_cinema_share", ascending=False)
            .iloc[0]["country"]
        ),
        "avg_short_form_index_2015_2019": round(
            float(country_year.loc[country_year["period"] == "2015-2019", "short_form_index"].mean()),
            2,
        ),
        "avg_short_form_index_2020_2025": round(
            float(country_year.loc[country_year["period"] == "2020-2025", "short_form_index"].mean()),
            2,
        ),
        "avg_mass_share_2015_2019": round(
            float(country_year.loc[country_year["period"] == "2015-2019", "mass_cinema_share"].mean()),
            2,
        ),
        "avg_mass_share_2020_2025": round(
            float(country_year.loc[country_year["period"] == "2020-2025", "mass_cinema_share"].mean()),
            2,
        ),
        "india_case_study": {
            "avg_short_form_index": round(float(india_rows["short_form_index"].mean()), 2),
            "avg_spectacle_cinema_index": round(
                float(india_rows["spectacle_cinema_index"].mean()), 2
            ),
            "avg_mass_cinema_share": round(float(india_rows["mass_cinema_share"].mean()), 2),
            "avg_story_cinema_share": round(float(india_rows["story_cinema_share"].mean()), 2),
            "prototype_note": (
                "India-focused values are synthetic prototype outputs used only to show "
                "how a real-data case study could be structured."
            ),
        },
    }
    summary_path = processed_dir / "analysis_summary.json"
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    paths["analysis_summary"] = summary_path
    return paths


def run_pipeline(base_dir: Path | str = ".") -> dict[str, object]:
    base_path = Path(base_dir)
    raw_paths = create_prototype_datasets(base_path)
    shortform_df, movie_df = clean_all(base_path)
    feature_paths = save_feature_tables(shortform_df, movie_df, base_path)
    country_year = pd.read_csv(feature_paths["country_year_features"])
    analysis_paths = save_analysis_outputs(country_year, base_path)
    figure_paths = create_all_figures(country_year, base_path)

    return {
        "raw_paths": raw_paths,
        "feature_paths": feature_paths,
        "analysis_paths": analysis_paths,
        "figure_paths": figure_paths,
        "country_year": country_year,
    }


def main() -> None:
    result = run_pipeline(Path.cwd())
    print("Pipeline completed.")
    print(f"Country-year rows: {len(result['country_year'])}")
    print("Generated figures:")
    for path in result["figure_paths"].values():
        print(f"- {path}")


if __name__ == "__main__":
    main()
