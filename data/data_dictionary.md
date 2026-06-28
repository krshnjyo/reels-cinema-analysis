# Data Dictionary

This project currently uses clearly labeled synthetic/prototype data. The column definitions below document the current CSV files and the intended real-data schema. Some commonly requested names are documented as aliases because the current files use more explicit column names.

## Raw Short-Form Interest Data

File: `data/raw/prototype_shortform_interest.csv`

| Column | Description |
| --- | --- |
| `country` | Country name for the observation. Current countries are India, USA, UK, France, South Korea, and Japan. |
| `year` | Calendar year, from 2015 to 2025. |
| `tiktok_interest` | Synthetic/prototype TikTok interest score on a 0-100 scale. |
| `instagram_reels_interest` | Synthetic/prototype Instagram Reels interest score on a 0-100 scale. This is the current schema name for `reels_interest`. |
| `reels_interest` | Documentation alias for `instagram_reels_interest`. |
| `youtube_shorts_interest` | Synthetic/prototype YouTube Shorts interest score on a 0-100 scale. This is the current schema name for `shorts_interest`. |
| `shorts_interest` | Documentation alias for `youtube_shorts_interest`. |
| `source_label` | Indicates that the current row comes from `synthetic_prototype` data. |

## Raw Movie Prototype Data

File: `data/raw/prototype_movies.csv`

| Column | Description |
| --- | --- |
| `country` | Country market assigned to the prototype top film. |
| `year` | Release or analysis year for the prototype top film. |
| `rank` | Prototype rank among top films for that country-year. |
| `movie_id` | Synthetic movie identifier. |
| `title` | Synthetic prototype film title. |
| `genres` | Pipe-separated prototype genres, such as `Action|Adventure` or `Drama|Romance`. This is the current schema name for the conceptual `genre` field. |
| `genre` | Documentation alias for the current `genres` column. Real data may store one primary genre or multiple genre labels. |
| `budget_musd` | Synthetic budget estimate in millions of US dollars. |
| `box_office_musd` | Synthetic box-office estimate in millions of US dollars. This is the current schema name for the conceptual `box_office` field. |
| `box_office` | Documentation alias for `box_office_musd`; future real data should define currency, market, and inflation treatment. |
| `imdb_rating` | Synthetic/prototype IMDb-style rating on a 0-10 scale. In a real-data version, this should be replaced with actual IMDb or other documented rating data where licensing permits. |
| `is_franchise` | Boolean prototype flag for whether the film belongs to a franchise. This is the current schema name for `franchise_flag`. |
| `franchise_flag` | Documentation alias for `is_franchise`. |
| `is_sequel` | Boolean prototype flag for whether the film is a sequel. This is the current schema name for `sequel_flag`. |
| `sequel_flag` | Documentation alias for `is_sequel`. |
| `vfx_heavy` | Boolean prototype flag for whether the film is treated as VFX-heavy. |
| `prototype_movie_type` | Synthetic generation label: `spectacle`, `story`, or `mixed`. This is used only for prototype construction and should not be treated as a real-world label. |
| `source_label` | Indicates that the current row comes from `synthetic_prototype` data. |

## Processed Movie Feature Data

File: `data/processed/movie_features.csv`

| Column | Description |
| --- | --- |
| `has_spectacle_genre` | Boolean flag indicating whether `genres` contains action, adventure, sci-fi, fantasy, superhero, or thriller. |
| `has_broad_spectacle_genre` | Boolean flag for the broader spectacle definition, including baseline spectacle genres plus animation and musical. |
| `has_story_genre` | Boolean flag indicating whether `genres` contains drama, romance, independent, art-house, or historical. |
| `high_budget_commercial` | Boolean flag for films above the 70th percentile of prototype budget. |
| `high_box_office_commercial` | Boolean flag for films above the 70th percentile of prototype box office. |
| `lower_budget_story_scale` | Boolean flag for films at or below the 35th percentile of prototype budget. |
| `spectacle_cinema_index` | Baseline 0-1 index combining spectacle genre, franchise, sequel, VFX-heavy, and high-budget signals. |
| `strict_spectacle_index` | Stricter 0-1 spectacle index that emphasizes spectacle genre, VFX-heavy films, high budget, and combined franchise/sequel status. |
| `broad_spectacle_index` | Broader 0-1 spectacle index that adds broader commercial and rating signals. |
| `story_driven_index` | 0-1 index combining story-oriented genre, non-franchise, non-sequel, lower-budget, and non-VFX-heavy signals. |
| `is_mass_cinema` | Boolean flag for films with `spectacle_cinema_index >= 0.60`. |
| `is_story_driven` | Boolean flag for films with `story_driven_index >= 0.60`. |

## Processed Country-Year Data

File: `data/processed/country_year_features.csv`

| Column | Description |
| --- | --- |
| `country` | Country for the country-year aggregate. |
| `year` | Calendar year for the aggregate. |
| `short_form_index` | Average of TikTok, Instagram Reels, and YouTube Shorts interest scores. |
| `spectacle_cinema_index` | Mean baseline spectacle cinema index across top prototype films for the country-year. |
| `strict_spectacle_index` | Mean strict spectacle index across top prototype films for the country-year. |
| `broad_spectacle_index` | Mean broad spectacle index across top prototype films for the country-year. |
| `story_driven_index` | Mean story-driven index across top prototype films for the country-year. |
| `mass_cinema_share` | Percentage of top prototype films classified as mass/spectacle-driven. |
| `story_cinema_share` | Percentage of top prototype films classified as story-driven. |
| `avg_budget_musd` | Average synthetic budget in millions of US dollars. |
| `avg_box_office_musd` | Average synthetic box office in millions of US dollars. |
| `period` | Time window used for pre/post comparison: `2015-2019` or `2020-2025`. |
| `dataset_type` | Indicates that the current data is `synthetic_prototype`. |

## Sensitivity Analysis Data

File: `data/processed/sensitivity_analysis.csv`

| Column | Description |
| --- | --- |
| `scoring_method` | Name of the spectacle scoring definition being tested. |
| `index_column` | Country-year feature column used for the tested scoring definition. |
| `correlation_with_short_form_index` | Correlation between `short_form_index` and the selected spectacle index. Prototype-only and non-causal. |
| `average_index_value` | Average value of the selected spectacle index. |
| `minimum_index_value` | Minimum country-year value of the selected spectacle index. |
| `maximum_index_value` | Maximum country-year value of the selected spectacle index. |
| `interpretation_note` | Reminder that the output is a prototype-only association, not causal evidence. |

