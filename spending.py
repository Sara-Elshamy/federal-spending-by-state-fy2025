"""Which state gets the most federal money? It depends on which column you read.
USAspending.gov API, FY2025 (Oct 1 2024 - Sep 30 2025), all award types, by state.
Compares 'recipient location' (where the contractor/grantee is registered) with
'place of performance' (where the work happens), per person (USAspending population field)."""
import json, urllib.request, pandas as pd
def geo(scope):
    body = {"scope": scope, "geo_layer": "state", "filters": {"time_period": [{"start_date": "2024-10-01", "end_date": "2025-09-30"}]}}
    r = json.load(urllib.request.urlopen(urllib.request.Request("https://api.usaspending.gov/api/v2/search/spending_by_geography/",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}), timeout=120))
    return pd.DataFrame(r["results"])[["shape_code", "display_name", "aggregated_amount", "population", "per_capita"]]
rec, pop = geo("recipient_location"), geo("place_of_performance")
df = rec.merge(pop, on=["shape_code", "display_name"], suffixes=("_recip", "_perf"))
df = df[df.population_recip.notna() & (df.population_recip > 0)]
df["pc_recip"] = df.aggregated_amount_recip / df.population_recip
df["pc_perf"] = df.aggregated_amount_perf / df.population_perf
df["rank_recip"] = df.pc_recip.rank(ascending=False).astype(int)
df["rank_perf"] = df.pc_perf.rank(ascending=False).astype(int)
df["shift"] = df.rank_recip - df.rank_perf
df["ratio"] = df.aggregated_amount_recip / df.aggregated_amount_perf
tot_r, tot_p = df.aggregated_amount_recip.sum(), df.aggregated_amount_perf.sum()
print(f"Total awarded, recipient view ${tot_r/1e12:.2f}T vs performance view ${tot_p/1e12:.2f}T")
cols = ["display_name", "pc_recip", "rank_recip", "pc_perf", "rank_perf", "shift", "ratio"]
print("\nTop 10 per person, recipient location:\n", df.sort_values("pc_recip", ascending=False)[cols].head(10).round(2).to_string(index=False))
print("\nTop 10 per person, place of performance:\n", df.sort_values("pc_perf", ascending=False)[cols].head(10).round(2).to_string(index=False))
print("\nBiggest rank moves:\n", df.reindex(df["shift"].abs().sort_values(ascending=False).index)[cols].head(8).round(2).to_string(index=False))
print("\nSpearman rank correlation between the two views:", round(df.pc_recip.corr(df.pc_perf, method="spearman"), 3))
df.to_csv("state_federal_awards_fy2025.csv", index=False)
