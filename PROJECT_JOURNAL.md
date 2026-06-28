# Project Journal

## Why I Chose This Topic

I chose this topic because short-form video platforms and cinema culture often overlap in everyday audience behavior. Film songs, trailers, edits, memes, actor clips, and fan reactions circulate heavily on platforms like TikTok, Instagram Reels, and YouTube Shorts. I wanted to turn that cultural observation into a data science project that could be explored carefully and honestly.

## What Problem I Wanted To Explore

The main problem was whether short-form video interest is associated with changes in cinema consumption patterns across countries, especially preference for spectacle-driven or mass cinema. The goal was not to prove that short-form video changed cinema taste. Instead, the goal was to design a reproducible workflow that could compare countries, track changes over time, and test associations once real data is added.

## Features Engineered

- `short_form_index`: average of TikTok, Instagram Reels, and YouTube Shorts interest scores.
- `spectacle_cinema_index`: baseline score for spectacle or mass cinema characteristics.
- `strict_spectacle_index`: stricter score that emphasizes spectacle genre, VFX-heavy films, high budget, and combined franchise/sequel signals.
- `broad_spectacle_index`: broader score that also includes commercial performance and high prototype IMDb ratings.
- `story_driven_index`: score for drama, romance, independent, art-house, historical, non-franchise, and lower-budget story-oriented indicators.
- `mass_cinema_share`: share of top films in a country-year classified as mass/spectacle-driven.
- `story_cinema_share`: share of top films in a country-year classified as story-driven.
- `period`: comparison window for 2015-2019 versus 2020-2025.

## What I Learned

- A portfolio project becomes stronger when it clearly separates data limitations from workflow quality.
- Feature engineering choices matter, especially when categories like "mass cinema" and "story-driven cinema" are simplified into numeric indicators.
- Sensitivity analysis helps show whether a finding depends heavily on one scoring definition.
- A good data project needs documentation, assumptions, limitations, and reproducible outputs, not just charts.
- AI assistance can speed up project construction, but the project still needs human review, interpretation, and honest disclosure.

## Limitations

- The current dataset is synthetic/prototype data and is not evidence about real country-level cinema behavior.
- The project uses country-year aggregates, which cannot explain individual audience choices.
- The scoring methods simplify complex film categories.
- Public real-world data can be incomplete, inconsistent, or unavailable across countries.
- Correlation and regression results are descriptive only and do not establish causality.
- Factors such as streaming adoption, pandemic closures, ticket prices, marketing budgets, release calendars, and local star systems are not fully modeled.

## What I Would Improve Next

- Replace prototype data with real IMDb non-commercial title data.
- Use TMDB metadata for genres, budgets, collections/franchises, and popularity signals.
- Add Google Trends data for TikTok, Instagram Reels, and YouTube Shorts.
- Add consistent public box-office data by country and year.
- Validate the spectacle/story scoring system with real examples.
- Add fixed effects, robustness checks, and documented assumptions.
- Compare country-specific case studies, starting with India as a structured example.

## Short Timeline Of Project Development

- Step 1: Defined the research question and selected countries and years.
- Step 2: Built a reproducible project structure with raw data, processed data, source code, figures, notebook, and reports.
- Step 3: Created clearly labeled synthetic/prototype data because live data access was not guaranteed.
- Step 4: Engineered short-form, spectacle, story-driven, mass-share, and story-share features.
- Step 5: Added descriptive statistics, trend analysis, pre/post comparison, correlation analysis, regression, and clustering.
- Step 6: Added transparency documentation, a project journal, a data dictionary, sensitivity analysis, and an India-focused mini case study.
- Step 7: Regenerated the notebook, Markdown report, PDF report, processed data, and charts.

## How This Project Can Be Defended in an Interview

**Why did you choose this topic?**  
I chose it because short-form video platforms are now a major place where film culture circulates, and I wanted to study that cultural pattern with a reproducible data science workflow.

**Is the data real?**  
No. The current version uses clearly labeled synthetic/prototype data. The project is designed so real IMDb, TMDB, Google Trends, and box-office data can be added later.

**Did AI generate this?**  
AI/Codex assisted with code generation, structure, and documentation. The project is disclosed as AI-assisted, and the review, interpretation, and improvement plan are part of my learning process.

**What did you learn?**  
I learned how to build a complete project workflow, define engineered features, avoid causal overclaims, add sensitivity analysis, and communicate limitations clearly.

**How would you improve it?**  
I would replace the prototype data with real data, validate the scoring system, add controls and robustness checks, and expand the India case study with real country-specific evidence.
