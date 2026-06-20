import json
import pandas as pd

with open("data/raw/match_40381.json", "r", encoding="utf-8") as file:
    data = json.load(file)

summary = []

for innings in data["scorecard"]:

    summary.append({
        "team_name": innings["batteamname"],
        "score": innings["score"],
        "wickets": innings["wickets"],
        "overs": innings["overs"],
        "run_rate": innings["runrate"]
    })

df = pd.DataFrame(summary)

print(df)

df.to_csv(
    "data/processed/match_summary.csv",
    index=False
)

print("Match summary saved successfully")