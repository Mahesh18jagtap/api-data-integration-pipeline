import requests
import json
import os

url = "https://cricbuzz-cricket.p.rapidapi.com/mcenter/v1/40381/hscard"

headers = {
    "x-rapidapi-key": "836d92d818msh3f76a220105838dp16a15cjsnd2eac2125657",
    "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)

data = response.json()

os.makedirs("data/raw", exist_ok=True)

with open("data/raw/match_40381.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

print("JSON saved successfully")