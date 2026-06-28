# From Reels to Mass Cinema: A Cross-Country Data Analysis of Short-Form Video Culture and Cinema Consumption Patterns

**Project type:** Personal Data Science Portfolio Project  
**Dataset status:** Clearly labeled synthetic/prototype dataset  
**Countries:** India, USA, UK, France, South Korea, Japan  
**Time period:** 2015-2025

## 1. Abstract

This project explores whether short-form video interest is associated with audience preference for spectacle-driven or mass cinema across six countries. The current version uses a clearly labeled prototype dataset because live public access to IMDb, TMDB, Google Trends, and box-office datasets may not be available in the coding environment. The analysis is designed as a reproducible personal portfolio workflow: it creates raw data, cleans it, engineers indices, produces exploratory visualizations, and summarizes descriptive patterns.

In the prototype data, the short-form video index and spectacle cinema index show a correlation of **0.37**. A simple descriptive regression estimates a slope of **0.0015** spectacle-index points per one-point increase in the short-form index, with R-squared of **0.14**. These results are only a workflow demonstration and should not be interpreted as evidence that short-form video changed cinema preferences.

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
5. Run descriptive statistics, country comparisons, year-wise trend analysis, pre/post comparison, correlation analysis, simple regression, and optional clustering.
6. Save processed tables and visualizations for reproducible reporting.

The pre/post comparison uses 2015-2019 as the earlier period and 2020-2025 as the later period, reflecting the broader period when short-form video formats became more visible globally.

## 6. Feature Engineering

**short_form_index** is calculated as the average of TikTok, Instagram Reels, and YouTube Shorts interest scores on a 0-100 scale.

**spectacle_cinema_index** scores each movie using action, adventure, sci-fi, fantasy, superhero, or thriller genres; franchise status; sequel status; VFX-heavy status; and high-budget commercial scale.

**story_driven_index** scores each movie using drama, romance, independent, art-house, or historical genres; non-franchise status; non-sequel status; lower-budget scale; and non-VFX-heavy presentation.

**mass_cinema_share** is the percentage of top movies in a country-year with spectacle_cinema_index >= 0.60.

**story_cinema_share** is the percentage of top movies in a country-year with story_driven_index >= 0.60.

## 7. Results

### Country-wise comparison

| country | avg_short_form_index | avg_spectacle_cinema_index | avg_story_driven_index | avg_mass_cinema_share | avg_story_cinema_share |
| --- | --- | --- | --- | --- | --- |
| India | 54.19 | 0.54 | 0.4 | 59.84 | 31.83 |
| USA | 53.77 | 0.53 | 0.4 | 58.34 | 32.58 |
| Japan | 44.46 | 0.44 | 0.48 | 43.2 | 36.36 |
| UK | 47.12 | 0.38 | 0.51 | 41.66 | 42.43 |
| South Korea | 53.58 | 0.4 | 0.54 | 40.16 | 48.49 |
| France | 38.9 | 0.36 | 0.56 | 36.37 | 48.48 |

In the prototype analysis, **India** has the highest average mass cinema share, while **South Korea** has the highest average story-driven cinema share. This is an observed prototype pattern, not a factual claim about those countries' real box-office behavior.

### Pre/post comparison

| country | period | avg_short_form_index | avg_spectacle_cinema_index | avg_mass_cinema_share | avg_story_cinema_share |
| --- | --- | --- | --- | --- | --- |
| France | 2015-2019 | 12.37 | 0.32 | 33.32 | 55.0 |
| France | 2020-2025 | 61.0 | 0.39 | 38.92 | 43.05 |
| India | 2015-2019 | 20.8 | 0.46 | 50.0 | 35.0 |
| India | 2020-2025 | 82.02 | 0.6 | 68.05 | 29.18 |
| Japan | 2015-2019 | 16.27 | 0.41 | 36.68 | 38.34 |
| Japan | 2020-2025 | 67.95 | 0.46 | 48.63 | 34.72 |
| South Korea | 2015-2019 | 23.25 | 0.32 | 28.32 | 60.0 |
| South Korea | 2020-2025 | 78.86 | 0.47 | 50.02 | 38.9 |
| UK | 2015-2019 | 18.45 | 0.36 | 40.0 | 43.34 |
| UK | 2020-2025 | 71.02 | 0.41 | 43.05 | 41.67 |
| USA | 2015-2019 | 22.09 | 0.54 | 60.02 | 31.66 |
| USA | 2020-2025 | 80.17 | 0.52 | 56.93 | 33.35 |

Across all countries in the prototype data, the average short-form index increases from **18.87** in 2015-2019 to **73.50** in 2020-2025. The average mass cinema share changes from **41.39%** to **50.93%** over the same periods.

### Correlation and regression

The prototype correlation between short_form_index and spectacle_cinema_index is **0.37**. The simple regression model is descriptive and uses short_form_index as the only predictor. It estimates:

- Intercept: **0.3672**
- Slope: **0.0015**
- R-squared: **0.14**
- Method: **sklearn LinearRegression**

The positive association in this prototype dataset suggests that the workflow can detect and report cross-country patterns when richer real-world data is inserted later.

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

## 10. Conclusion

This personal portfolio project demonstrates a complete, reproducible data science workflow for studying whether short-form video interest is associated with spectacle-driven or mass cinema preferences across countries. In the prototype data, short-form interest and spectacle cinema indicators move together, but the finding is only a demonstration of the analytical approach.

The project is suitable for GitHub, a resume, and LinkedIn because it combines data generation, cleaning, feature engineering, visualization, descriptive modeling, reporting, and careful communication of limitations.

## 11. Future Work

Future versions can replace the prototype data with real IMDb, TMDB, Google Trends, and box-office data. A stronger version could add country fixed effects, release-calendar controls, pandemic period controls, streaming penetration metrics, robustness checks, and transparent data documentation. It could later be expanded toward an IEEE-style or academic paper, but the current version is only a personal portfolio project and does not make peer-reviewed claims.
