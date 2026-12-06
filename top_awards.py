import json, urllib.request
def post(body):
    return json.load(urllib.request.urlopen(urllib.request.Request("https://api.usaspending.gov/api/v2/search/spending_by_award/", data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}), timeout=120))
for st, codes in [("ND", ["06", "10"]), ("CT", ["06", "10"]), ("KY", ["06", "10"]), ("MN", ["06", "10"]), ("VI", ["02", "03", "04", "05"])]:
    r = post({"filters": {"time_period": [{"start_date": "2024-10-01", "end_date": "2025-09-30"}], "place_of_performance_locations": [{"country": "USA", "state": st}], "award_type_codes": codes},
              "fields": ["Award ID", "Recipient Name", "Award Amount", "Awarding Agency", "Description", "CFDA Number"], "limit": 4, "sort": "Award Amount", "order": "desc"})
    for x in r["results"]:
        print(st, "|", (x["Recipient Name"] or "")[:38], "|", f"${(x['Award Amount'] or 0)/1e9:,.1f}B", "|", (x["Awarding Agency"] or "")[:35], "|", x.get("CFDA Number"), "|", (x.get("Description") or "")[:60])
