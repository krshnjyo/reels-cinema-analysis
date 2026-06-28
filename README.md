# From Reels to Mass Cinema

## A Cross-Country Data Analysis of Short-Form Video Culture and Cinema Consumption Patterns

**Project type:** Personal Data Science Portfolio Project  
**Repository URL:** https://github.com/krshnjyo/reels-cinema-analysis.git

**Current data status:** This version is prototype-based and uses clearly labeled synthetic data. It demonstrates the workflow and does not claim to measure real-world audience behavior.

## Project Documentation

- [Project journal](PROJECT_JOURNAL.md)
- [Data dictionary](data/data_dictionary.md)

## Short Project Summary

This project explores whether short-form video interest is associated with changing cinema consumption patterns across countries, especially preference for spectacle-driven or mass cinema. It uses a reproducible Python workflow to generate prototype data, clean it, engineer features, analyze trends, create visualizations, and produce a research-style report.

The current version uses a clearly labeled synthetic/prototype dataset. It is designed so real IMDb, TMDB, Google Trends, and public box-office datasets can be inserted later.

## Why This Project Matters

Short-form video platforms shape how many audiences discover songs, stars, trailers, edits, memes, and film discourse. At the same time, cinema markets continue to debate the dominance of franchises, sequels, VFX-heavy spectacle films, and local mass entertainers. This project turns that cultural question into a transparent data science workflow while avoiding causal overclaims.

## Research Question

Is short-form video interest associated with increased audience preference for spectacle-driven or mass cinema across countries?

## Dataset Description

Countries included:

- India
- USA
- UK
- France
- South Korea
- Japan

Time period: 2015-2025

Prototype raw data:

- `data/raw/prototype_shortform_interest.csv`
- `data/raw/prototype_movies.csv`
- `data/raw/prototype_dataset_notice.md`

Processed data:

- `data/processed/country_year_features.csv`
- `data/processed/movie_features.csv`
- `data/processed/sensitivity_analysis.csv`
- summary tables for descriptive statistics, country comparison, yearly trends, pre/post comparison, correlations, clustering, and regression metadata

## Methodology

1. Generate clearly labeled prototype country-year short-form interest data.
2. Generate movie-level top-release prototype data.
3. Clean country names, years, platform scores, budgets, box-office fields, and boolean indicators.
4. Engineer `short_form_index`, `spectacle_cinema_index`, `strict_spectacle_index`, `broad_spectacle_index`, `story_driven_index`, `mass_cinema_share`, and `story_cinema_share`.
5. Run descriptive statistics, country-wise comparison, year-wise trend analysis, pre/post comparison, correlation analysis, simple regression, sensitivity analysis, and optional clustering.
6. Save charts, processed data, a Markdown report, and a PDF report.

## Feature Engineering

- `short_form_index`: average of TikTok, Instagram Reels, and YouTube Shorts interest scores.
- `spectacle_cinema_index`: baseline score using spectacle genre, franchise, sequel, VFX-heavy, and high-budget signals.
- `strict_spectacle_index`: stricter score that emphasizes spectacle genre, VFX-heavy status, high budget, and combined franchise/sequel indicators.
- `broad_spectacle_index`: broader score that also includes commercial performance and prototype IMDb-style rating signals.
- `story_driven_index`: score using drama, romance, independent, art-house, historical, non-franchise, non-sequel, lower-budget, and non-VFX-heavy signals.
- `mass_cinema_share`: percentage of top prototype films classified as spectacle-driven in a country-year.
- `story_cinema_share`: percentage of top prototype films classified as story-driven in a country-year.

## Key Charts

- ![Short-form video interest by country](figures/short_form_interest_by_country.png)
- ![Mass cinema share by country](figures/mass_cinema_share_by_country.png)
- ![Story-driven cinema share by country](figures/story_driven_share_by_country.png)
- ![Year-wise spectacle cinema trend](figures/spectacle_cinema_trend.png)
- ![Correlation heatmap](figures/correlation_heatmap.png)
- ![Short-form index vs spectacle cinema index](figures/shortform_vs_spectacle_scatter.png)
- ![Pre/post comparison chart](figures/pre_post_comparison.png)
- ![Sensitivity analysis](figures/sensitivity_analysis.png)

## Main Findings

Because the current data is synthetic/prototype data, the findings are best read as a demonstration of the workflow.

- The prototype correlation between `short_form_index` and `spectacle_cinema_index` is **0.37**.
- A simple descriptive regression estimates a slope of **0.0015** spectacle-index points per one-point increase in short-form interest, with **R-squared = 0.14**.
- Average short-form interest increases from **18.87** in 2015-2019 to **73.50** in 2020-2025 in the prototype data.
- Average mass cinema share changes from **41.39%** in 2015-2019 to **50.93%** in 2020-2025 in the prototype data.
- These patterns suggest an association in the prototype dataset only. They do not show that short-form video caused cinema preferences to change.

## Sensitivity Analysis

To avoid making the project depend on only one definition of spectacle cinema, the pipeline now compares three scoring definitions:

- `spectacle_cinema_index`: baseline definition using spectacle genre, franchise, sequel, VFX-heavy, and high-budget signals.
- `strict_spectacle_index`: stricter definition requiring stronger spectacle/franchise/VFX signals.
- `broad_spectacle_index`: broader definition that also includes commercial performance and prototype IMDb-style rating signals.

In the prototype data, the correlation with `short_form_index` is:

| Scoring method | Correlation |
| --- | --- |
| Baseline spectacle index | 0.3715 |
| Strict spectacle index | 0.3499 |
| Broad spectacle index | 0.3786 |

These values are close but not identical, which is useful: it shows how the observed association changes when the definition of spectacle cinema changes. This is still prototype-only and non-causal.

## Mini Case Study: India and Mass Cinema

This section is only a demonstration of how an India-focused case study could be structured with real data later. In the synthetic prototype data, India has an average `short_form_index` of **54.19**, average `spectacle_cinema_index` of **0.54**, average `mass_cinema_share` of **59.85%**, and average `story_cinema_share` of **31.83%**.

A real India case study would require verified film-level box-office data, regional language coverage, star/franchise metadata, release calendar controls, and real short-form interest data. The current numbers should not be interpreted as real evidence about Indian cinema audiences.

## Limitations

- The current dataset is synthetic/prototype data, not real market evidence.
- The cinema categories are simplified into engineered indicators.
- Country-year aggregates cannot explain individual audience behavior.
- Correlation and regression do not establish causality.
- External factors such as streaming growth, pandemic theater closures, ticket prices, marketing budgets, release calendars, and local star systems are not fully modeled.

## How to Run the Project

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/analysis.py
python src/reporting.py
```

To run the notebook:

```bash
jupyter notebook notebooks/reels_cinema_analysis.ipynb
```

## Project Website

The website is a simple Next.js presentation layer for the report. The Jupyter Notebook remains the analysis file.

```bash
cd website
npm install
npm run dev
```

## Folder Structure

```text
reels-cinema-analysis/
|-- data/
|   |-- raw/
|   |-- processed/
|   `-- data_dictionary.md
|-- notebooks/
|   `-- reels_cinema_analysis.ipynb
|-- reports/
|   |-- final_report.md
|   `-- final_report.pdf
|-- website/
|   |-- pages/
|   |-- public/
|   |-- styles/
|   |-- package.json
|   |-- next.config.js
|   `-- README.md
|-- figures/
|   `-- sensitivity_analysis.png
|-- src/
|   |-- data_collection.py
|   |-- data_cleaning.py
|   |-- feature_engineering.py
|   |-- analysis.py
|   |-- visualization.py
|   `-- reporting.py
|-- PROJECT_JOURNAL.md
|-- README.md
|-- requirements.txt
|-- .gitignore
`-- LICENSE
```

## Technologies Used

- Python
- pandas
- NumPy
- matplotlib
- seaborn
- scikit-learn
- Jupyter Notebook
- ReportLab

## Resume Bullet

Built a reproducible Python data science portfolio project analyzing the association between short-form video interest and spectacle-driven cinema preference across six countries, including prototype data generation, feature engineering, correlation/regression analysis, clustering, visualizations, and a research-style report.

## 2-Line Resume Project Description

Developed a cross-country data analysis workflow studying whether short-form video interest is associated with spectacle-driven or mass cinema indicators from 2015-2025.  
Implemented data generation, cleaning, feature engineering, visualization, correlation/regression analysis, clustering, and automated Markdown/PDF reporting in Python.

## LinkedIn Post Draft

I built a new personal data science portfolio project: **From Reels to Mass Cinema**.

The project explores whether short-form video interest is associated with audience preference for spectacle-driven or mass cinema across India, USA, UK, France, South Korea, and Japan from 2015-2025. The current version uses clearly labeled prototype data, avoids causal claims, and focuses on a reproducible workflow: data cleaning, feature engineering, visualization, correlation analysis, simple regression, clustering, and a research-style report.

GitHub: https://github.com/krshnjyo/reels-cinema-analysis.git

## How This Project Can Be Defended in an Interview

**Why did you choose this topic?**

I chose it because short-form video platforms are now a major place where film culture circulates, and I wanted to turn that observation into a reproducible data science workflow.

**Is the data real?**

No. The current version uses clearly labeled synthetic/prototype data. It is a workflow demonstration that can later be upgraded with real IMDb, TMDB, Google Trends, and box-office data.

**What does this project demonstrate?**

It demonstrates a complete prototype data science workflow: data generation, cleaning, feature engineering, visualization, correlation analysis, sensitivity analysis, reporting, and careful communication of limitations.

**What are the main limitations?**

The dataset is synthetic/prototype data, the feature definitions simplify complex cinema categories, and country-year aggregates cannot explain individual audience behavior.

**How would you improve it with real data?**

I would replace prototype data with real datasets, validate the scoring rules, add stronger controls, and expand the India case study using verified country-specific evidence.

## GitHub Repository Description

Personal data science portfolio project analyzing associations between short-form video interest and spectacle-driven cinema preference across countries using Python, prototype data, visualizations, and reproducible reporting.

## Future Real-Data Upgrade Plan

- Replace prototype data with real IMDb non-commercial datasets.
- Add TMDB metadata using an API key.
- Add Google Trends data for TikTok, Instagram Reels, and YouTube Shorts.
- Add public box-office data where available.
- Include country fixed effects, pandemic period controls, streaming penetration variables, and release calendar controls.
- Add robustness checks for alternate spectacle/story-driven scoring rules.
- Document missing data, source coverage, country-specific caveats, and validation decisions before making any real-world claims.
