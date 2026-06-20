import json

with open("data/raw/match_40381.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(data["scorecard"][0]["batsman"][0])