import json, urllib.request, pandas as pd
def geo(extra):
    f = {"time_period": [{"start_date": "2024-10-01", "end_date": "2025-09-30"}]}; f.update(extra)
    r = json.load(urllib.request.urlopen(urllib.request.Request("https://api.usaspending.gov/api/v2/search/spending_by_geography/",
        data=json.dumps({"scope": "place_of_performance", "geo_layer": "state", "filters": f}).encode(), headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}), timeout=120))
    return pd.DataFrame(r["results"]).set_index("display_name")
allx = geo({}); mb = geo({"program_numbers": ["93.774"]}); ma = geo({"program_numbers": ["93.773"]})
df = pd.DataFrame({"all": allx.aggregated_amount, "partB_93774": mb.aggregated_amount, "partA_93773": ma.aggregated_amount, "pop": allx.population}).fillna(0)
df = df[df["pop"] > 0]
df["excl_medicare"] = df["all"] - df.partB_93774 - df.partA_93773
for c in ["all", "excl_medicare"]: df["pc_" + c] = df[c] / df["pop"]; df["rank_" + c] = df["pc_" + c].rank(ascending=False).astype(int)
tot = df.partB_93774.sum() + df.partA_93773.sum()
top = (df.partB_93774 + df.partA_93773).sort_values(ascending=False)
print(f"Medicare A+B (93.773/93.774) FY2025: ${tot/1e12:.2f}T = {tot/df['all'].sum():.0%} of all award dollars")
print("Share of Medicare A+B booked in top 5 states:", (top.head(5).sum() / tot).round(3), list(top.head(5).index))
print("Population share of those 5 states:", round(df.loc[top.head(5).index, "pop"].sum() / df["pop"].sum(), 3))
print(df.sort_values("pc_all", ascending=False)[["pc_all", "rank_all", "pc_excl_medicare", "rank_excl_medicare"]].head(12).round(0).to_string())
print("\nNew top 10 excluding Medicare A+B:\n", df.sort_values("pc_excl_medicare", ascending=False)[["pc_excl_medicare", "rank_all"]].head(10).round(0).to_string())
for s in ["North Dakota", "Minnesota", "Kentucky", "Connecticut", "New York", "Florida"]:
    print(s, "rank all", df.loc[s, "rank_all"], "-> excl. Medicare", df.loc[s, "rank_excl_medicare"])
df.to_csv("state_awards_with_medicare_split_fy2025.csv")
