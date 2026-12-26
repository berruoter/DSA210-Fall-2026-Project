"""Turn the notebook outputs into docs/data.js, which the website reads.

Run the notebooks first (01 to 04), then: python scripts/build_site_data.py
"""
import json
import shutil
from pathlib import Path

import pandas as pd
import plotly

ROOT = Path(__file__).resolve().parent.parent
PROCESSED, DOCS = ROOT / "data/processed", ROOT / "docs"

df = pd.read_csv(PROCESSED / "diary_enriched.csv", parse_dates=["Watched Date"])
used = df[df["watch_type"] != "ambiguous"].sort_values("Watched Date")


def records(d):
    return json.loads(d.to_json(orient="records"))


entries = pd.DataFrame({
    "name": used["Name"], "year": used["Year"], "date": used["Watched Date"].dt.strftime("%Y-%m-%d"),
    "wy": used["watch_year"], "type": used["watch_type"], "votes": used["vote_count"].astype(int),
    "rating": used["Rating"], "genres": used["genres"].str.replace("|", ", ", regex=False),
})
yearly = (used.groupby(["watch_type", "watch_year"])["vote_count"]
          .agg(n="size", q25=lambda s: s.quantile(.25), median="median", q75=lambda s: s.quantile(.75))
          .reset_index())

# Comfort films: at least three rewatches in the diary
n_rewatch = used[used["watch_type"] == "rewatch"].groupby(["Name", "Year"]).size()
comfort = [{"name": n, "year": int(y), "rewatches": int(c)}
           for (n, y), c in n_rewatch[n_rewatch >= 3].sort_values(ascending=False, kind="stable").items()]

data = {
    "entries": records(entries),
    "yearly": records(yearly),
    "comfort": comfort,
    "robustness": records(pd.read_csv(PROCESSED / "robustness.csv")),
    "decomposition": records(pd.read_csv(PROCESSED / "decomposition.csv")),
    "genres": records(pd.read_csv(PROCESSED / "genre_trends.csv")),
}
DOCS.mkdir(exist_ok=True)
(DOCS / "data.js").write_text("window.DATA = " + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")
shutil.copy(Path(plotly.__file__).parent / "package_data/plotly.min.js", DOCS / "plotly.min.js")
print(f"{len(entries)} entries, {len(comfort)} comfort films -> {DOCS / 'data.js'}")
