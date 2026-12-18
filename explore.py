import json
from pathlib import Path
import pandas as pd


days = ["2026-12-16", "2026-12-17", "2026-12-18"]
rows = []

for day in days:
    for page in [1, 2, 3, 4]:
        path = Path(f"data/{day}/MX_page{page}.json")
        with open(path, encoding="utf-8") as f:
            data = json.load(f)

        for video in data["items"]:
            rows.append({
                "day": day,
                "id": video["id"],
                "views": int(video["statistics"]["viewCount"]),
                "category": int(video["snippet"]["categoryId"]),
            })

df = pd.DataFrame(rows)

dias_por_video = df.groupby("id")["day"].count()

print(dias_por_video.value_counts())
print(dias_por_video.mean())