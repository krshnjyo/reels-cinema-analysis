"""Generate the Markdown and PDF report artifacts."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


PROJECT_TITLE = (
    "From Reels to Mass Cinema: A Cross-Country Data Analysis of Short-Form "
    "Video Culture and Cinema Consumption Patterns"
)


def _load_summary(base_dir: Path) -> dict:
    summary_path = base_dir / "data" / "processed" / "analysis_summary.json"
    return json.loads(summary_path.read_text(encoding="utf-8"))


def _load_tables(base_dir: Path) -> dict[str, pd.DataFrame]:
    processed_dir = base_dir / "data" / "processed"
    return {
        "country": pd.read_csv(processed_dir / "country_comparison.csv"),
        "pre_post": pd.read_csv(processed_dir / "pre_post_comparison.csv"),
        "correlation": pd.read_csv(processed_dir / "correlation_matrix.csv", index_col=0),
        "sensitivity": pd.read_csv(processed_dir / "sensitivity_analysis.csv"),
    }


def _markdown_table(df: pd.DataFrame, max_rows: int = 12) -> str:
    display = df.head(max_rows).copy()
    headers = [str(column) for column in display.columns]
    rows = [[str(value) for value in row] for row in display.to_numpy()]
    table_lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    table_lines.extend("| " + " | ".join(row) + " |" for row in rows)
    return "\n".join(table_lines)


def build_report_markdown(base_dir: Path | str = ".") -> str:
    base_path = Path(base_dir)
    summary = _load_summary(base_path)
    tables = _load_tables(base_path)
    country_table = tables["country"].round(2)
    pre_post = tables["pre_post"].round(2)
    sensitivity_table = tables["sensitivity"].round(4)
    corr = summary["shortform_spectacle_correlation"]
    regression = summary["regression"]
    india_case = summary["india_case_study"]

    report = f"""# {PROJECT_TITLE}

**Project type:** Personal Data Science Portfolio Project  
**Dataset status:** Clearly labeled synthetic/prototype dataset  
**Countries:** India, USA, UK, France, South Korea, Japan  
**Time period:** 2015-2025

## 1. Abstract

This project explores whether short-form video interest is associated with audience preference for spectacle-driven or mass cinema across six countries. The current version uses a clearly labeled prototype dataset because live public access to IMDb, TMDB, Google Trends, and box-office datasets may not be available in the coding environment. The analysis is designed as a reproducible personal portfolio workflow: it creates raw data, cleans it, engineers indices, produces exploratory visualizations, and summarizes descriptive patterns.

In the prototype data, the short-form video index and spectacle cinema index show a correlation of **{corr:.2f}**. A simple descriptive regression estimates a slope of **{regression["slope_short_form_index"]:.4f}** spectacle-index points per one-point increase in the short-form index, with R-squared of **{regression["r_squared"]:.2f}**. These results are only a workflow demonstration and should not be interpreted as evidence that short-form video changed cinema preferences.

## 2. Introduction

Short-form video platforms such as TikTok, Instagram Reels, and YouTube Shorts have changed how audiences encounter music, celebrities, memes, edits, trailers, and film discourse. At the same time, popular cinema markets have seen continued attention around franchise films, action spectacles, VFX-heavy films, sequels, and local mass entertainers. A useful data science question is whether interest in short-form video culture appears alongside changes in the composition of top films.

This project treats that question as a portfolio-grade analysis rather than an academic claim. It emphasizes reproducibility, transparent assumptions, and careful language. The project avoids causal claims and uses terms such as associated with, correlated with, observed pattern, and suggests.

## 3. Research Question

**Is short-form video interest associated with increased audience preference for spectacle-driven or mass cinema across countries?**

The analysis compares India, USA, UK, France, South Korea, and Japan from 2015 to 2025. It asks whether country-year short-form interest is associated with spectacle-oriented cinema indicators and mass cinema share in the prototype top-movie sample.

## 4. Data Sources

The intended real-world data sources are:

- IMDb non-commercial datasets for movie titles, genres, release years, and identifiers.
- TMDB movie metadata for budgets, franchise information, genres, and popularity fields if an API key is available.
- Public box-office data where legally available and consistently structured.
- Google Trends or manually structured trend scores for TikTok, Instagram Reels, and YouTube Shorts.

The current dataset is synthetic/prototype data stored in `data/raw/`. It contains country-year platform interest scores and movie-level top-release records. The repository includes `data/raw/prototype_dataset_notice.md` to make this status explicit.

## 5. Methodology

The workflow follows a standard data science pipeline:

1. Generate or load raw country-year short-form interest data and movie-level top-release data.
2. Clean country names, years, numeric scores, budgets, box-office estimates, and boolean franchise indicators.
3. Engineer platform, spectacle, story-driven, and share metrics.
4. Aggregate movie-level data to country-year observations.
5. Run descriptive statistics, country comparisons, year-wise trend analysis, pre/post comparison, correlation analysis, simple regression, sensitivity analysis, and optional clustering.
6. Save processed tables and visualizations for reproducible reporting.

The pre/post comparison uses 2015-2019 as the earlier period and 2020-2025 as the later period, reflecting the broader period when short-form video formats became more visible globally.

## 6. Feature Engineering

**short_form_index** is calculated as the average of TikTok, Instagram Reels, and YouTube Shorts interest scores on a 0-100 scale.

**spectacle_cinema_index** scores each movie using action, adventure, sci-fi, fantasy, superhero, or thriller genres; franchise status; sequel status; VFX-heavy status; and high-budget commercial scale.

**story_driven_index** scores each movie using drama, romance, independent, art-house, or historical genres; non-franchise status; non-sequel status; lower-budget scale; and non-VFX-heavy presentation.

**mass_cinema_share** is the percentage of top movies in a country-year with spectacle_cinema_index >= 0.60.

**story_cinema_share** is the percentage of top movies in a country-year with story_driven_index >= 0.60.

The improved workflow also includes `strict_spectacle_index` and `broad_spectacle_index` to test whether the main association changes under alternate definitions of spectacle cinema.

## 7. Results

### Country-wise comparison

{_markdown_table(country_table)}

In the prototype analysis, **{summary["highest_avg_mass_share_country"]}** has the highest average mass cinema share, while **{summary["highest_avg_story_share_country"]}** has the highest average story-driven cinema share. This is an observed prototype pattern, not a factual claim about those countries' real box-office behavior.

### Pre/post comparison

{_markdown_table(pre_post)}

Across all countries in the prototype data, the average short-form index increases from **{summary["avg_short_form_index_2015_2019"]:.2f}** in 2015-2019 to **{summary["avg_short_form_index_2020_2025"]:.2f}** in 2020-2025. The average mass cinema share changes from **{summary["avg_mass_share_2015_2019"]:.2f}%** to **{summary["avg_mass_share_2020_2025"]:.2f}%** over the same periods.

### Correlation and regression

The prototype correlation between short_form_index and spectacle_cinema_index is **{corr:.2f}**. The simple regression model is descriptive and uses short_form_index as the only predictor. It estimates:

- Intercept: **{regression["intercept"]:.4f}**
- Slope: **{regression["slope_short_form_index"]:.4f}**
- R-squared: **{regression["r_squared"]:.2f}**
- Method: **{regression["method"]}**

The positive association in this prototype dataset suggests that the workflow can detect and report cross-country patterns when richer real-world data is inserted later.

### Sensitivity analysis

The sensitivity analysis compares how the association changes when spectacle cinema is defined three ways: baseline, strict, and broad.

{_markdown_table(sensitivity_table)}

In the prototype data, the baseline correlation is **{summary["sensitivity_correlations"]["baseline_spectacle_index"]:.2f}**, the strict correlation is **{summary["sensitivity_correlations"]["strict_spectacle_index"]:.2f}**, and the broad correlation is **{summary["sensitivity_correlations"]["broad_spectacle_index"]:.2f}**. The values are similar but not identical, which shows that feature definitions matter. This is still a prototype-only association and should not be interpreted causally.

### Mini Case Study: India and Mass Cinema

This India-focused section is only a demonstration of how a real country case study could be structured. In the synthetic prototype data, India has an average short_form_index of **{india_case["avg_short_form_index"]:.2f}**, an average spectacle_cinema_index of **{india_case["avg_spectacle_cinema_index"]:.2f}**, an average mass_cinema_share of **{india_case["avg_mass_cinema_share"]:.2f}%**, and an average story_cinema_share of **{india_case["avg_story_cinema_share"]:.2f}%**.

With real data, an India case study should account for regional language industries, star systems, local franchise structures, release timing, song and trailer circulation, ticket-price differences, and verified box-office sources. The current values do not describe real Indian audience behavior.

## 8. Discussion

The analysis suggests a possible association between short-form video interest and spectacle-oriented cinema indicators in the synthetic prototype data. This fits the project question, but the result is intentionally limited: the dataset was generated for workflow demonstration, and the observed association reflects prototype assumptions rather than measured audience behavior.

The most useful contribution of the project is the reusable structure. With real data, the same pipeline can compare countries, track changes by year, and test whether different cinema markets show similar or different relationships between short-form video culture and cinema consumption patterns.

## 9. Limitations

- The current dataset is synthetic/prototype data and should not be treated as real market evidence.
- The feature definitions simplify complex film categories into measurable indicators.
- Google Trends, IMDb, TMDB, and box-office data can have coverage gaps, naming mismatches, regional differences, and access restrictions.
- A country-year aggregate cannot capture individual audience behavior.
- Correlation and simple regression do not establish causality.
- External factors such as streaming growth, pandemic-era theater closures, ticket prices, local star systems, marketing budgets, and franchise release calendars are not fully modeled.
- The India mini case study is a structure demonstration only; it is not a factual claim about Indian cinema markets.
- The prototype IMDb-style ratings, budget values, and box-office values are generated fields and should be replaced before making real-world claims.
- The sensitivity analysis tests scoring definitions, but it does not solve real-data measurement error or missing-data bias.

## 10. Conclusion

This personal portfolio project demonstrates a complete, reproducible data science workflow for studying whether short-form video interest is associated with spectacle-driven or mass cinema preferences across countries. In the prototype data, short-form interest and spectacle cinema indicators move together, but the finding is only a demonstration of the analytical approach.

The project is suitable for GitHub, a resume, and LinkedIn because it combines data generation, cleaning, feature engineering, visualization, descriptive modeling, reporting, and careful communication of limitations.

## 11. Future Real-Data Upgrade Plan

The next version should replace prototype data with documented real sources. IMDb non-commercial datasets can provide title metadata and release-year structure. TMDB can add genres, collections, budgets, popularity fields, and franchise metadata if an API key is available. Google Trends can provide platform-interest proxies for TikTok, Instagram Reels, and YouTube Shorts. Public box-office datasets can be added where licensing and country coverage are acceptable.

Once real data is added, the project should include validation checks, country-specific caveats, fixed effects, pandemic-period controls, streaming adoption proxies, release-calendar controls, alternate scoring definitions, and robustness checks. Only after those improvements would the work be closer to an academic paper-style project.

## 12. How This Project Can Be Defended in an Interview

**Why did you choose this topic?**

I chose it because short-form video platforms are now a major place where film culture circulates, and I wanted to turn that observation into a reproducible data science workflow.

**Is the data real?**

No. The current version uses clearly labeled synthetic/prototype data. It demonstrates the workflow and can later be upgraded with real IMDb, TMDB, Google Trends, and box-office data.

**What does this project demonstrate?**

It demonstrates how to structure a reproducible prototype workflow, engineer cinema-preference indicators, test sensitivity to assumptions, and communicate limitations clearly.

**What are the main limitations?**

The data is synthetic/prototype data, the scoring definitions simplify complex cinema categories, and country-year aggregates cannot explain individual audience behavior.

**How would you improve it with real data?**

I would replace the prototype data with real datasets, validate the scoring rules, add stronger statistical controls, and expand the India case study with verified country-specific evidence.

## 13. Future Work

Future versions can replace the prototype data with real IMDb, TMDB, Google Trends, and box-office data. A stronger version could add country fixed effects, release-calendar controls, pandemic period controls, streaming penetration metrics, robustness checks, and transparent data documentation. It could later be expanded toward an IEEE-style or academic paper, but the current version is only a personal portfolio project and does not make peer-reviewed claims.
"""
    return report


def write_markdown_report(base_dir: Path | str = ".") -> Path:
    base_path = Path(base_dir)
    report_path = base_path / "reports" / "final_report.md"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(build_report_markdown(base_path), encoding="utf-8")
    return report_path


def write_pdf_report(base_dir: Path | str = ".") -> Path:
    """Create a readable PDF report from the generated Markdown content."""

    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import inch
    from reportlab.platypus import (
        Image,
        ListFlowable,
        ListItem,
        PageBreak,
        Paragraph,
        SimpleDocTemplate,
        Spacer,
        Table,
        TableStyle,
    )

    base_path = Path(base_dir)
    report_path = write_markdown_report(base_path)
    pdf_path = base_path / "reports" / "final_report.pdf"

    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="ProjectTitle",
            parent=styles["Title"],
            fontSize=19,
            leading=23,
            spaceAfter=14,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SmallBody",
            parent=styles["BodyText"],
            fontSize=9,
            leading=12,
        )
    )
    styles["Heading1"].fontSize = 14
    styles["Heading1"].leading = 18
    styles["Heading2"].fontSize = 12
    styles["Heading2"].leading = 15

    def page_footer(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#555555"))
        footer = f"Prototype portfolio report | Page {doc.page}"
        canvas.drawRightString(7.5 * inch, 0.45 * inch, footer)
        canvas.restoreState()

    summary = _load_summary(base_path)
    tables = _load_tables(base_path)
    india_case = summary["india_case_study"]
    story = [
        Paragraph(PROJECT_TITLE, styles["ProjectTitle"]),
        Paragraph(
            "Personal Data Science Portfolio Project | Synthetic/prototype dataset | 2015-2025",
            styles["SmallBody"],
        ),
        Spacer(1, 0.18 * inch),
        Paragraph("1. Abstract", styles["Heading1"]),
        Paragraph(
            "This project explores whether short-form video interest is associated with audience preference for spectacle-driven or mass cinema across six countries. The current version uses a clearly labeled prototype dataset and does not make causal or real-market claims.",
            styles["BodyText"],
        ),
        Spacer(1, 0.12 * inch),
        Paragraph("2. Introduction", styles["Heading1"]),
        Paragraph(
            "Short-form video platforms have become important spaces for film discovery, trailers, fan edits, and star circulation. This report uses a portfolio-grade prototype workflow to examine whether short-form interest can be compared with spectacle-oriented cinema indicators while keeping the data limitations explicit.",
            styles["BodyText"],
        ),
        Spacer(1, 0.12 * inch),
        Paragraph("3. Research Question", styles["Heading1"]),
        Paragraph(
            "Is short-form video interest associated with increased audience preference for spectacle-driven or mass cinema across countries?",
            styles["BodyText"],
        ),
        Spacer(1, 0.12 * inch),
        Paragraph("4. Data Sources", styles["Heading1"]),
        Paragraph(
            "The intended real-data upgrade path includes IMDb, TMDB, Google Trends, and public box-office sources. The current repository uses synthetic/prototype country-year and movie-level data stored under data/raw, so the results demonstrate workflow structure rather than real market behavior.",
            styles["BodyText"],
        ),
        Spacer(1, 0.12 * inch),
        Paragraph("5. Methodology", styles["Heading1"]),
        ListFlowable(
            [
                ListItem(Paragraph(item, styles["BodyText"]))
                for item in [
                    "Generate clearly labeled prototype country-year and movie-level data.",
                    "Clean and validate fields for countries, years, platform scores, budgets, and franchise indicators.",
                    "Engineer short_form_index, baseline/strict/broad spectacle indices, story_driven_index, mass_cinema_share, and story_cinema_share.",
                    "Run descriptive statistics, trend analysis, pre/post comparison, correlation, regression, clustering, and sensitivity analysis.",
                    "Save reproducible figures, processed tables, Markdown report, and PDF report.",
                ]
            ],
            bulletType="bullet",
        ),
        Spacer(1, 0.12 * inch),
        Paragraph("6. Feature Engineering", styles["Heading1"]),
        ListFlowable(
            [
                ListItem(Paragraph(item, styles["BodyText"]))
                for item in [
                    "short_form_index averages TikTok, Instagram Reels, and YouTube Shorts interest scores.",
                    "spectacle_cinema_index summarizes spectacle genre, franchise, sequel, VFX-heavy, and budget signals.",
                    "strict_spectacle_index and broad_spectacle_index test alternate definitions of spectacle cinema.",
                    "story_driven_index, mass_cinema_share, and story_cinema_share summarize contrasting cinema preference indicators.",
                ]
            ],
            bulletType="bullet",
        ),
        Spacer(1, 0.12 * inch),
        Paragraph("7. Results", styles["Heading1"]),
        Paragraph(
            f"The prototype correlation between short_form_index and spectacle_cinema_index is {summary['shortform_spectacle_correlation']:.2f}. The descriptive regression slope is {summary['regression']['slope_short_form_index']:.4f}, with R-squared of {summary['regression']['r_squared']:.2f}. These are prototype-only, non-causal findings.",
            styles["BodyText"],
        ),
    ]

    country_table = tables["country"][
        [
            "country",
            "avg_short_form_index",
            "avg_spectacle_cinema_index",
            "avg_mass_cinema_share",
            "avg_story_cinema_share",
        ]
    ].round(2)
    country_table = country_table.rename(
        columns={
            "country": "Country",
            "avg_short_form_index": "Short-form",
            "avg_spectacle_cinema_index": "Spectacle idx",
            "avg_mass_cinema_share": "Mass share %",
            "avg_story_cinema_share": "Story share %",
        }
    )
    table_data = [country_table.columns.tolist()] + country_table.values.tolist()
    table = Table(
        table_data,
        repeatRows=1,
        hAlign="LEFT",
        colWidths=[1.15 * inch, 1.05 * inch, 1.20 * inch, 1.15 * inch, 1.15 * inch],
    )
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#255c99")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#cccccc")),
                ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 7),
                ("FONT", (0, 1), (-1, -1), "Helvetica", 7),
                ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
            ]
        )
    )
    sensitivity_pdf = tables["sensitivity"][
        ["scoring_method", "correlation_with_short_form_index", "average_index_value"]
    ].copy()
    sensitivity_pdf["correlation_with_short_form_index"] = sensitivity_pdf[
        "correlation_with_short_form_index"
    ].round(4)
    sensitivity_pdf["average_index_value"] = sensitivity_pdf["average_index_value"].round(4)
    sensitivity_pdf = sensitivity_pdf.rename(
        columns={
            "scoring_method": "Scoring method",
            "correlation_with_short_form_index": "Correlation",
            "average_index_value": "Average index",
        }
    )
    sensitivity_data = [sensitivity_pdf.columns.tolist()] + sensitivity_pdf.values.tolist()
    sensitivity_table = Table(
        sensitivity_data,
        repeatRows=1,
        hAlign="LEFT",
        colWidths=[2.5 * inch, 1.25 * inch, 1.25 * inch],
    )
    sensitivity_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#255c99")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#cccccc")),
                ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 7),
                ("FONT", (0, 1), (-1, -1), "Helvetica", 7),
                ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
            ]
        )
    )
    story.extend(
        [
            Spacer(1, 0.12 * inch),
            table,
            PageBreak(),
            Paragraph("8. Sensitivity Analysis", styles["Heading1"]),
            Paragraph(
                "The sensitivity analysis compares baseline, strict, and broad spectacle definitions. The correlation changes modestly across definitions, showing that feature definitions matter even in prototype data.",
                styles["BodyText"],
            ),
            Spacer(1, 0.08 * inch),
            sensitivity_table,
        ]
    )

    figure_files = [
        "short_form_interest_by_country.png",
        "mass_cinema_share_by_country.png",
        "story_driven_share_by_country.png",
        "spectacle_cinema_trend.png",
        "correlation_heatmap.png",
        "shortform_vs_spectacle_scatter.png",
        "pre_post_comparison.png",
        "sensitivity_analysis.png",
    ]
    story.append(Paragraph("9. Visual Evidence", styles["Heading1"]))
    for figure_name in figure_files:
        figure_path = base_path / "figures" / figure_name
        if figure_path.exists():
            story.append(Image(str(figure_path), width=6.4 * inch, height=3.9 * inch))
            story.append(Spacer(1, 0.12 * inch))

    story.extend(
        [
            PageBreak(),
            Paragraph("10. Mini Case Study: India and Mass Cinema", styles["Heading1"]),
            Paragraph(
                f"This India-focused section is only a demonstration of how a real case study could be structured. In the synthetic prototype data, India has an average short_form_index of {india_case['avg_short_form_index']:.2f}, average spectacle_cinema_index of {india_case['avg_spectacle_cinema_index']:.2f}, average mass_cinema_share of {india_case['avg_mass_cinema_share']:.2f}%, and average story_cinema_share of {india_case['avg_story_cinema_share']:.2f}%. These values are not real evidence about Indian cinema audiences.",
                styles["BodyText"],
            ),
            Spacer(1, 0.12 * inch),
            Paragraph("11. Discussion", styles["Heading1"]),
            Paragraph(
                "The prototype results suggest that the analytical structure can compare short-form interest with cinema preference indicators, but the observed association reflects generated data. The reusable value is the workflow: the same pipeline can be rerun with verified sources and stronger controls.",
                styles["BodyText"],
            ),
            Spacer(1, 0.12 * inch),
            Paragraph("12. Limitations", styles["Heading1"]),
            ListFlowable(
                [
                    ListItem(Paragraph(item, styles["BodyText"]))
                    for item in [
                        "The current dataset is synthetic/prototype data and is not real market evidence.",
                        "Feature definitions simplify cinema categories for demonstration.",
                        "Country-year aggregates cannot explain individual audience behavior.",
                        "Correlation and regression do not establish causality.",
                        "The India mini case study is a structure demonstration only.",
                        "Prototype IMDb-style ratings, budgets, and box-office values must be replaced before making real-world claims.",
                        "External factors such as pandemic closures, streaming adoption, release calendars, ticket prices, and marketing are not fully modeled.",
                    ]
                ],
                bulletType="bullet",
            ),
            Spacer(1, 0.12 * inch),
            Paragraph("13. Conclusion", styles["Heading1"]),
            Paragraph(
                "The project demonstrates a reproducible personal portfolio workflow for analyzing associations between short-form video interest and cinema preference indicators. The current version remains a prototype-based portfolio project, not an academic or peer-reviewed study.",
                styles["BodyText"],
            ),
            Spacer(1, 0.12 * inch),
            Paragraph("14. Future Real-Data Upgrade Plan", styles["Heading1"]),
            Paragraph(
                "Future versions can replace prototype data with IMDb, TMDB, Google Trends, and box-office datasets; validate scoring rules; add country fixed effects, pandemic controls, streaming proxies, and release-calendar controls; and expand country-specific case studies.",
                styles["BodyText"],
            ),
            Spacer(1, 0.12 * inch),
            Paragraph("15. Future Work", styles["Heading1"]),
            Paragraph(
                "Future work should document real data coverage, handle missingness, validate scoring decisions, expand country-specific context, and add robustness checks before making any real-world claims.",
                styles["BodyText"],
            ),
            Spacer(1, 0.12 * inch),
            Paragraph("16. How This Project Can Be Defended in an Interview", styles["Heading1"]),
            Paragraph(
                "Q1: Why this topic? Because short-form video is a major place where film culture circulates. Q2: Is the data real? No, it is clearly labeled prototype data. Q3: What does the project demonstrate? A reproducible workflow, feature engineering, sensitivity analysis, and careful reporting. Q4: What are the main limitations? Prototype data, simplified scoring definitions, and country-year aggregation. Q5: How would you improve it with real data? Add real data, validate scoring, add controls, and deepen the India case study.",
                styles["BodyText"],
            ),
            Paragraph(f"Markdown source: {report_path}", styles["SmallBody"]),
        ]
    )

    document = SimpleDocTemplate(
        str(pdf_path),
        pagesize=letter,
        rightMargin=0.55 * inch,
        leftMargin=0.55 * inch,
        topMargin=0.55 * inch,
        bottomMargin=0.65 * inch,
    )
    document.build(story, onFirstPage=page_footer, onLaterPages=page_footer)
    return pdf_path


def main() -> None:
    base_path = Path.cwd()
    md_path = write_markdown_report(base_path)
    pdf_path = write_pdf_report(base_path)
    print(f"Wrote Markdown report: {md_path}")
    print(f"Wrote PDF report: {pdf_path}")


if __name__ == "__main__":
    main()
