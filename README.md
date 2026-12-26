# 🎬 Discover Niche, Rewatch Popular: Six Years of My Letterboxd Diary

**DSA 210 – Introduction to Data Science, Term Project**

> **Research question:** *As the years go by, do I discover less and less popular films, while the films I rewatch stay popular?*

## Presentation
- 🌐 **[Interactive website](https://berruoter.github.io/DSA210-Fall-2026-Project/)**: hover over any film, search for a title, and follow the story chart by chart.
- 📄 **[Slides (PDF)](presentation/slides.pdf)**: the whole project in nine slides, opens directly on GitHub.

The summary below also works on its own.

![Median popularity of first watches and rewatches per year](figures/03_discoveries_vs_rewatches.png)

## Short answer
- **Yes for discoveries.** The films I watch for the first time became less popular from 2020 to 2026 (Spearman ρ = −0.33, p < 0.001), about **24 % fewer TMDB votes per year**.
- **Rewatches show no significant trend** (ρ = +0.05, p = 0.43). Their yearly median stays above 6,000 votes.
- **The two trends really differ** (interaction p < 0.001).
- **It is more than an effect of newer films.** Watching newer films goes together with about 30 % of the drop. About 70 % is not explained by film age, horror or language.

## Motivation
I have kept a Letterboxd diary since September 2020. I wanted to know whether my taste moves away from mainstream films over time, or whether that happens only when I explore something new.

## Data

| Source | What it contains | Used for |
|---|---|---|
| **My Letterboxd export** (personal data) | 580 diary entries, Sep 2020 – Nov 2026 | Watch date, rewatch flag, my rating |
| **TMDB**, The Movie Database (enrichment, which I collected through the TMDB API) | Metadata for 455 of my 458 diary titles | Vote count, release date, genre, language |

**How I measure popularity:** the number of TMDB users who rated a film (*vote count*). Vote counts are very skewed, so I analyse them on a log10 scale.

### Data cleaning
- I removed three entries without a usable film match: two TV series and one ambiguous title.
- **I checked the rewatch flag.** 25 entries had no "rewatch" tick, although I had marked the film as watched more than a day earlier. I treat them as *ambiguous* and leave them out. Many are famous films, so keeping them would have made the trend look stronger.
- **Final sample:** 333 first watches and 219 rewatches.

## Exploratory analysis
The share of niche films (under 1,000 votes) among my first watches grew from 6 % in 2020 to 35 % in 2026, while the share of popular films (5,000+) fell from 41 % to 18 %. The 2020 and 2021 values are based on only 17 and 15 films.

![First watches by popularity group](figures/04_popularity_groups.png)

## Hypothesis tests

| | Question | Result | Supported? |
|---|---|---|---|
| **H1** | Does the popularity of my first watches change over time? | ρ = −0.33, p < 0.001; −24 % votes per year (95 % CI −31 % to −17 %) | ✅ Yes, it falls |
| **H2** | Does the popularity of my rewatches change over time? | ρ = +0.05, p = 0.43; +4 % per year (95 % CI −6 % to +16 %) | ⚪ No significant change |
| **H3** | Are the two trends different? | Interaction p < 0.001 | ✅ Yes |

![Trend for first watches and rewatches](figures/06_trend_first_vs_rewatch.png)

## Is the result an artefact?
New films have had less time to collect votes, and I now watch more new releases (18 % of first watches in 2020, 75 % in 2026). This could create a fake trend, so I tested it in several ways:

![Robustness checks](figures/07_robustness.png)

- The drop remains when I compare films from the same release period, and when I use only films released by 2019.
- After controlling for film age, horror and language, it shrinks from −24 % to −18 % per year. **So part of the drop comes from watching newer films, but not all of it.**
- A permutation test that shuffles whole months gives p = 0.0001.

- Within 2023–2026 alone the drop is smaller and not significant (p = 0.07), although the interval still includes the overall −24 %.

## Going deeper: when, why and where?

**When?** The yearly medians seem to flatten after 2024, so I tested whether the drop changed speed. There is **no significant evidence** for it (best break date August 2025, bootstrap p = 0.15).

**Why?** I split the drop into the parts that go together with newer films, more horror and the language mix. Most of it remains unexplained by these, which is consistent with a change in taste but does not prove it.

![What explains the drop](figures/09_decomposition.png)

**Where?** All ten genres with at least 30 first watches point down. Six are significant after Holm correction, and drama has the steepest estimate (−40 % per year).

![Trend in each genre](figures/10_genre_trends.png)

## Does going niche pay off?
Not in my ratings. Among first watches, I give popular films 3.85 on average and niche films 2.84 (ρ = +0.39, p < 0.001).

![My rating by popularity group](figures/05_rating_by_popularity.png)

## Limitations
- **Exploratory:** I chose this hypothesis after looking at the data, so new data should confirm it.
- **Vote counts are a snapshot** from when the TMDB data was collected, not from the day I watched each film.
- **Correlation is not causation.** I may simply be running out of popular films that I have not seen.
- **One person:** the results describe me, not Letterboxd users in general.
- **Uneven years:** 2020 and 2021 have few entries, and some 2022–2023 entries were logged late.

## Repository structure
```
data/raw/                         Letterboxd export
data/processed/films_tmdb.csv     TMDB metadata for the films in my diary
data/processed/diary_enriched.csv Clean table created by notebook 01
data/processed/ (other files)    Result tables created by notebooks 03 and 04
notebooks/01_data_preparation.ipynb
notebooks/02_exploratory_analysis.ipynb
notebooks/03_hypothesis_tests.ipynb
notebooks/04_deeper_analysis.ipynb
figures/                          Figures created by the notebooks
scripts/build_site_data.py        Turns the results into the website data
docs/                             Interactive website (GitHub Pages)
presentation/slides.pdf           Slides (slides.html is their source)
```

## How to run
```bash
pip install -r requirements.txt
jupyter notebook notebooks/       # run 01, 02, 03 and 04 in order
python scripts/build_site_data.py # update the website data
```
No API key is needed, because the TMDB data is already in the repository.

*This product uses the TMDB API but is not endorsed or certified by TMDB.*
