"""
build_fact.py

Construye la tabla de hechos fact_trending a partir de los JSON crudos
que guarda ingest.py en data/AAAA-MM-DD/.

Grano: una fila = un video, en un día, en un país.
Salida: data/fact_trending.csv, listo para subir a BigQuery.
"""

import csv
import json
from pathlib import Path

DATA = Path("data")
countries = ["MX", "CO", "AR", "ES", "US"]
rows = []

# Recorre cada carpeta de día que exista en data/ (en orden de fecha).
for day_folder in sorted(DATA.iterdir()):
    # data/ también tiene archivos sueltos (categories.csv): solo nos sirven las carpetas.
    if not day_folder.is_dir():
        continue
    day = day_folder.name  # el nombre de la carpeta es la fecha, ej. "2026-12-21"

    for country in countries:
        # La posición en el top se reinicia en cada día y país.
        # No se usa página × 50 porque algunas páginas traen menos de 50 videos.
        rank = 1

        for page in [1, 2, 3, 4]:
            path = day_folder / f"{country}_page{page}.json"
            with open(path, encoding="utf-8") as f:
                data = json.load(f)

            # Cada elemento de "items" es un video, en el orden del ranking.
            for video in data["items"]:
                stats = video["statistics"]
                rows.append({
                    # Llaves hacia las dimensiones
                    "video_id": video["id"],
                    "date": day,
                    "country_code": country,
                    "category_id": int(video["snippet"]["categoryId"]),
                    # Medidas del día
                    "rank_position": rank,
                    "view_count": int(stats["viewCount"]),
                    # .get() evita error si el campo no viene (likes ocultos)
                    "like_count": int(stats.get("likeCount", 0)),
                    # Sin commentCount = comentarios desactivados: queda vacío, no 0
                    "comment_count": stats.get("commentCount"),
                })
                rank = rank + 1  # siguiente posición

# Guarda todas las filas en un CSV. Las columnas salen de las llaves del diccionario.
with open(DATA / "fact_trending.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(len(rows), "filas")