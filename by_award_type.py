import json, urllib.request, pandas as pd
def geo(codes):
    body = {"scope": "place_of_performance", "geo_layer": "state", "filters": {"time_period": [{"start_date": "2024-10-01", "end_date": "2025-09-30"}], "award_type_codes": codes}}
    r = json.load(urllib.request.urlopen(urllib.request.Request("https://api.usaspending.gov/api/v2/search/spending_by_geography/",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}), timeout=120))
    return pd.DataFrame(r["results"]).set_index("display_name")
cats = {"contracts": ["A", "B", "C", "D"], "grants": ["02", "03", "04", "05"], "direct_payments": ["06", "10"], "loans": ["07", "08"], "insurance+other": ["09", "11", "-1"]}
out = pd.DataFrame({k: geo(v).aggregated_amount for k, v in cats.items()}).fillna(0)
pop = geo(sum(cats.values(), [])).population
pc = out.div(pop, axis=0)
print((out.sum() / 1e9).round(0).to_string())
print(pc.loc[["North Dakota", "U.S. Virgin Islands", "District Of Columbia", "Connecticut", "Kentucky", "Minnesota", "New York", "California", "Texas"]].round(0).to_string())
out.to_csv("by_award_type_fy2025.csv")
