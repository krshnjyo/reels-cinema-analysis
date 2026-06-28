"""Visualization functions for the portfolio analysis."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


sns.set_theme(style="whitegrid", context="notebook")
PALETTE = ["#255c99", "#ef476f", "#06d6a0", "#f4a261", "#8e7dbe", "#2a9d8f"]


def _save_current_figure(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches="tight")
    plt.close()
    return path


def plot_short_form_interest(country_year: pd.DataFrame, figures_dir: Path) -> Path:
    plt.figure(figsize=(10, 6))
    sns.lineplot(
        data=country_year,
        x="year",
        y="short_form_index",
        hue="country",
        marker="o",
        palette=PALETTE,
    )
    plt.title("Short-Form Video Interest by Country (Prototype Data)")
    plt.xlabel("Year")
    plt.ylabel("Short-form index (0-100)")
    plt.legend(title="Country", bbox_to_anchor=(1.02, 1), loc="upper left")
    return _save_current_figure(figures_dir / "short_form_interest_by_country.png")


def plot_mass_cinema_share(country_year: pd.DataFrame, figures_dir: Path) -> Path:
    plt.figure(figsize=(9, 5.5))
    summary = (
        country_year.groupby("country", as_index=False)["mass_cinema_share"]
        .mean()
        .sort_values("mass_cinema_share", ascending=False)
    )
    sns.barplot(
        data=summary,
        x="mass_cinema_share",
        y="country",
        hue="country",
        palette=PALETTE,
        legend=False,
    )
    plt.title("Average Mass Cinema Share by Country (2015-2025)")
    plt.xlabel("Average mass cinema share (%)")
    plt.ylabel("Country")
    return _save_current_figure(figures_dir / "mass_cinema_share_by_country.png")


def plot_story_cinema_share(country_year: pd.DataFrame, figures_dir: Path) -> Path:
    plt.figure(figsize=(9, 5.5))
    summary = (
        country_year.groupby("country", as_index=False)["story_cinema_share"]
        .mean()
        .sort_values("story_cinema_share", ascending=False)
    )
    sns.barplot(
        data=summary,
        x="story_cinema_share",
        y="country",
        hue="country",
        palette=PALETTE,
        legend=False,
    )
    plt.title("Average Story-Driven Cinema Share by Country (2015-2025)")
    plt.xlabel("Average story-driven cinema share (%)")
    plt.ylabel("Country")
    return _save_current_figure(figures_dir / "story_driven_share_by_country.png")


def plot_spectacle_trend(country_year: pd.DataFrame, figures_dir: Path) -> Path:
    plt.figure(figsize=(10, 6))
    sns.lineplot(
        data=country_year,
        x="year",
        y="spectacle_cinema_index",
        hue="country",
        marker="o",
        palette=PALETTE,
    )
    plt.title("Year-Wise Spectacle Cinema Index Trend")
    plt.xlabel("Year")
    plt.ylabel("Spectacle cinema index (0-1)")
    plt.legend(title="Country", bbox_to_anchor=(1.02, 1), loc="upper left")
    return _save_current_figure(figures_dir / "spectacle_cinema_trend.png")


def plot_correlation_heatmap(country_year: pd.DataFrame, figures_dir: Path) -> Path:
    numeric_columns = [
        "short_form_index",
        "spectacle_cinema_index",
        "story_driven_index",
        "mass_cinema_share",
        "story_cinema_share",
        "avg_budget_musd",
        "avg_box_office_musd",
    ]
    corr = country_year[numeric_columns].corr()
    plt.figure(figsize=(9, 7))
    sns.heatmap(corr, annot=True, cmap="vlag", center=0, fmt=".2f", linewidths=0.5)
    plt.title("Correlation Heatmap (Prototype Data)")
    return _save_current_figure(figures_dir / "correlation_heatmap.png")


def plot_shortform_vs_spectacle(country_year: pd.DataFrame, figures_dir: Path) -> Path:
    plt.figure(figsize=(8.5, 6))
    sns.regplot(
        data=country_year,
        x="short_form_index",
        y="spectacle_cinema_index",
        scatter_kws={"alpha": 0.75, "s": 55},
        line_kws={"color": "#ef476f", "linewidth": 2},
    )
    sns.scatterplot(
        data=country_year,
        x="short_form_index",
        y="spectacle_cinema_index",
        hue="country",
        palette=PALETTE,
        s=55,
        edgecolor="white",
        linewidth=0.5,
    )
    plt.title("Short-Form Index vs Spectacle Cinema Index")
    plt.xlabel("Short-form index (0-100)")
    plt.ylabel("Spectacle cinema index (0-1)")
    plt.legend(title="Country", bbox_to_anchor=(1.02, 1), loc="upper left")
    return _save_current_figure(figures_dir / "shortform_vs_spectacle_scatter.png")


def plot_pre_post_comparison(country_year: pd.DataFrame, figures_dir: Path) -> Path:
    summary = (
        country_year.groupby(["country", "period"], as_index=False)
        .agg(
            short_form_index=("short_form_index", "mean"),
            mass_cinema_share=("mass_cinema_share", "mean"),
        )
        .melt(
            id_vars=["country", "period"],
            value_vars=["short_form_index", "mass_cinema_share"],
            var_name="metric",
            value_name="value",
        )
    )
    summary["metric"] = summary["metric"].map(
        {
            "short_form_index": "Short-form index",
            "mass_cinema_share": "Mass cinema share (%)",
        }
    )

    grid = sns.catplot(
        data=summary,
        x="country",
        y="value",
        hue="period",
        col="metric",
        kind="bar",
        height=5,
        aspect=1.2,
        palette=["#255c99", "#ef476f"],
        sharey=False,
    )
    grid.set_axis_labels("", "Average value")
    grid.set_titles("{col_name}")
    for axis in grid.axes.flat:
        axis.tick_params(axis="x", rotation=35)
    grid.figure.suptitle("Pre/Post Comparison: 2015-2019 vs 2020-2025", y=1.05)
    path = figures_dir / "pre_post_comparison.png"
    grid.figure.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(grid.figure)
    return path


def create_all_figures(country_year: pd.DataFrame, base_dir: Path | str = ".") -> dict[str, Path]:
    figures_dir = Path(base_dir) / "figures"
    figure_paths = {
        "short_form_interest_by_country": plot_short_form_interest(country_year, figures_dir),
        "mass_cinema_share_by_country": plot_mass_cinema_share(country_year, figures_dir),
        "story_driven_share_by_country": plot_story_cinema_share(country_year, figures_dir),
        "spectacle_cinema_trend": plot_spectacle_trend(country_year, figures_dir),
        "correlation_heatmap": plot_correlation_heatmap(country_year, figures_dir),
        "shortform_vs_spectacle_scatter": plot_shortform_vs_spectacle(
            country_year, figures_dir
        ),
        "pre_post_comparison": plot_pre_post_comparison(country_year, figures_dir),
    }
    return figure_paths
