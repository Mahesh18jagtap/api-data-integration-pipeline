import json
import pandas as pd

# Load JSON file
with open("data/raw/match_40381.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# Get batsmen from first innings
batsmen = data["scorecard"][0]["batsman"]

# Create empty list
batting_records = []

# Loop through each batsman
for player in batsmen:

    batting_records.append({
        "name": player["name"],
        "runs": player["runs"],
        "balls": player["balls"],
        "fours": player["fours"],
        "sixes": player["sixes"],
        "strike_rate": player["strkrate"]
    })

# Convert to DataFrame
df = pd.DataFrame(batting_records)

print(df)

df.to_csv(
    "data/processed/batting_scorecard.csv",
    index=False
)

print("CSV saved successfully")