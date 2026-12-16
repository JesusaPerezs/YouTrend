import os
import json
import time
from datetime import date
from pathlib import Path

import requests
from dotenv import load_dotenv

# Carpeta donde vive este archivo (así funciona aunque lo corra el Programador de tareas)
PROJECT_DIR = Path(__file__).parent

# Leer la key desde .env
load_dotenv(PROJECT_DIR / ".env")
API_KEY = os.getenv("YOUTUBE_API_KEY")

URL = "https://www.googleapis.com/youtube/v3/videos"
COUNTRIES = ["MX", "CO", "AR", "ES", "US"]

# Una carpeta por día: data/2026-12-16/
today_folder = PROJECT_DIR / "data" / date.today().isoformat()
today_folder.mkdir(parents=True, exist_ok=True)

for country in COUNTRIES:
    page_token = None
    page_number = 1

    while True:
        params = {
            "part": "snippet,statistics,contentDetails",
            "chart": "mostPopular",
            "regionCode": country,
            "maxResults": 50,
            "key": API_KEY,
        }
        if page_token:
            params["pageToken"] = page_token

        response = requests.get(URL, params=params, timeout=30)

        # No usamos raise_for_status(): su mensaje incluye la URL con tu key
        if response.status_code != 200:
            print(f"Error {response.status_code} en {country} página {page_number}")
            print(response.text)
            break

        data = response.json()

        # Guardar la respuesta tal cual, sin transformar
        file_path = today_folder / f"{country}_page{page_number}.json"
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"{country} página {page_number}: {len(data['items'])} videos")

        page_token = data.get("nextPageToken")
        if not page_token:
            break

        page_number += 1
        time.sleep(0.5)