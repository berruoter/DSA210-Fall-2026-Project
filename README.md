# 🍂 Same Amount, Different Mood: How My Film Watching Changes With the Seasons

**DSA 210 – Introduction to Data Science, Term Project**


## Motivation
I have logged the films I watch on Letterboxd since 2020. Like many people, I feel that I watch films differently in autumn and winter than in spring and summer. This project uses my own Letterboxd history, enriched with film metadata from TMDB, to test that feeling month by month.

**Research question:** *Does my film-watching behaviour change across the months and seasons of the year, and if so, what changes: how much I watch, what I watch, or how I watch?*

**Short answer so far:** I found no significant seasonal difference in **how much** I watch (number of films, film length). **How** I watch does change: I rewatch less in late autumn, choose more serious films in winter, and write more reviews in the colder months.

## Data

### 1. Letterboxd export (personal data)
This is the official export of my own Letterboxd account (Settings → Import & Export → Export your data).

| File | Rows | Used for |
|---|---|---|
| `diary.csv` | 580 entries / 456 films (Sep 2020 – Nov 2026) | Main table: watch date, rating, rewatch flag |
| `reviews.csv` | 334 | Whether I wrote a review, review length, review sentiment |
| `watchlist.csv` | 785 | Dates I added films to my watchlist |
| `ratings.csv`, `watched.csv` | 543 / 1196 | Context only. `watched.csv` has **no watch dates**, so it cannot be used for month analysis |
| `profile.csv`, `comments.csv` | 1 / 3 | Not used (personal fields removed) |

### 2. TMDB API (online enrichment)
Each diary film was matched on title + year with [TMDB](https://developer.themoviedb.org/) (`/search/movie` → `/movie/{id}`). From TMDB I collected the genres, runtime, release date, original language, vote count, vote average and collection (series) ID.
- 455 of 458 titles were matched. Four wrong automatic matches were fixed by hand. *Requiem (2021)* could not be matched reliably. *The Queen's Gambit* and *Adolescence* are TV series, so I excluded them.
- Three short films under 40 minutes are excluded from the runtime analyses.
- The API key is read from an environment variable and is never stored in the repository.

### Derived variables
- **Season / month group:** calendar month of the *watch date*. The main contrast is **cold months (Sep–Feb) vs warm months (Mar–Aug)**. I also compare **summer (Jun–Aug) vs winter (Dec–Feb)**.
- **Tone (from TMDB genres):**
  - *light*: Comedy, Animation, Family or Music, or Romance without Drama/Crime, and in all cases no Horror or Thriller.
  - *serious*: Drama, History or War, with no Comedy, Animation, Family or Music.
  - *other*: everything else, mostly horror and thrillers.

## Hypotheses and results

The tests are adjusted for year (year fixed effects) and use Holm correction across all of the month hypotheses. I also checked whether each effect points the same way in each year.

### ✅ Supported: *how* I watch changes

| # | Hypothesis | Result |
|---|---|---|
| H1 | **I rewatch less in late autumn.** | Rewatch share is **24 %** in Oct–Dec vs **44 %** in the rest of the year (year-adjusted logistic regression p ≈ 0.001). The effect has the same direction in 5 of 6 years. |
| H2 | **I watch more serious films in winter.** | Among light + serious films, the serious share is **15 %** in summer vs **32 %** in winter (Fisher exact p = 0.04). |
| H3 | **I write more reviews in the colder months.** | I review about 9 percentage points more films in Sep–Feb than in Mar–Aug (p ≈ 0.013; same direction in 5/6 years). It is not significant after Holm correction, so I treat it as suggestive. |
| H4 *(side result)* | **My ratings are closer to the TMDB consensus in the colder months.** | The absolute gap between my rating and the TMDB average is smaller in Sep–Feb (p ≈ 0.009; same direction in 6/6 years). It is not significant after Holm correction. |

### ⚪ Not supported: *how much* and *what* I watch stay similar

| Hypothesis | Result |
|---|---|
| I watch more films in some months | Not significant. Cold months average 9.0 films/month vs 6.6 in warm months (Welch p = 0.20; Kruskal–Wallis across 12 months p = 0.72). Single months drive the totals, e.g. 43 films in Sep 2022. An equivalence test (TOST, ±3 films/month) is **not** significant either, so the data cannot show that the counts are equal. |
| I watch longer films in winter | No. Mean runtime is 110 min in cold months vs 111 min in warm months. TOST shows that the difference is **within ±5 minutes** (p = 0.003). |
| More horror in October / genre mix by month | No significant month effect after correction. Horror is the top genre in every month. |
| Genre diversity (entropy) varies by month | No (p = 0.59). |
| I watch new releases vs older films in different months | No robust effect. The first result disappears once bulk-logged days are removed. |
| Popularity (TMDB vote count) by month | No (p = 0.20). |
| Non-English films by month | Inconclusive: only 5 % of my films are not in English. |
| Review sentiment (VADER) by month | No (p = 0.52). Many reviews are in Turkish, which VADER cannot score. |
| Review length by month | The 12-month test is significant (p = 0.002), but the pattern changes from year to year, so I do not count it as a finding. |
| Watchlist additions follow the months | No (p = 0.91). Letterboxd removes a film from the watchlist once it is watched, so the export cannot show whether I follow through on my watchlist. |

**Interpretation:** a non-significant result does **not** prove that something is independent of the season. I only claim "no significant seasonal effect was found", and I claim equivalence only where a TOST supports it (runtime).

## Methods
- **EDA:** monthly tables of counts, runtimes, genres, ratings, rewatches and reviews, normalised by how many years each month is covered.
- **Tests:** Mann–Whitney U, Welch t-test, χ², Fisher exact, Kruskal–Wallis, Spearman correlation.
- **Regression with year effects:** OLS or logistic regression of `outcome ~ month (or cold) + year`, compared with `outcome ~ year` using a likelihood-ratio test.
- **Multiple comparisons:** Holm correction across all month hypotheses.
- **Equivalence testing:** TOST for the null results on count and runtime.
- **Robustness:**
  1. Year-by-year sign consistency for every effect.
  2. Re-running all tests without "bulk logging" days (6 or more films on one date). In 2022–23 I back-filled my history, e.g. 21 films are logged on 4 Sep 2022. These days make "same-day binge" and "late logging" measures unusable, so I dropped both measures.

## Limitations
- **Exploratory, not pre-registered.** I chose the month groupings (Oct–Dec, Sep–Feb) after looking at the data. The results should be confirmed on future data. 2026 can serve as a partial hold-out, and it shows the same direction for the rewatch and rating effects.
- **n = 1:** this describes my own habits, not people in general.
- **Back-filled entries:** the watch dates of back-logged films may be approximate.
- **Genre-based tone:** "light" and "serious" are a rule on TMDB genres, not a judgement of each film.
- **Mixed-language reviews** limit the sentiment analysis.

## Repository structure
```
data/raw/            Letterboxd export CSVs
data/processed/      (planned) TMDB-enriched film and diary tables
notebooks/           01_eda.ipynb (initial EDA), (planned) 02_tmdb_enrichment, 03_seasonality
figures/             Generated figures
requirements.txt
```

## How to run
```bash
pip install -r requirements.txt
export TMDB_API_KEY=...        # your own key, never commit it
jupyter notebook notebooks/
```

