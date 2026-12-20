import os
import csv
from pathlib import Path

import requests
from dotenv import load_dotenv

PROJECT_DIR = Path(__file__).parent
load_dotenv(PROJECT_DIR / ".env")
API_KEY = os.getenv("YOUTUBE_API_KEY")

URL = "https://www.googleapis.com/youtube/v3/videoCategories"
params = {
    "part": "snippet",
    "regionCode": "MX",
    "hl": "es_419",
    "key": API_KEY,
}

response = requests.get(URL, params=params, timeout=30)
if response.status_code != 200:
    print(f"Error {response.status_code}")
    print(response.text)
    raise SystemExit

data = response.json()

csv_path = PROJECT_DIR / "data" / "categories.csv"
with open(csv_path, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["category_id", "category_name"])
    for item in data["items"]:
        writer.writerow([int(item["id"]), item["snippet"]["title"]])

print(f"{len(data['items'])} categorías guardadas en {csv_path}")