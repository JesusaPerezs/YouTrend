# Modelo estrella

## fact_trending
Grano: una fila = un video, en un día, en un país.
- video_id      (llave a dim_video)
- date          (llave a dim_date)
- country_code  (llave a dim_country)
- category_id   (llave a dim_category)
- rank_position
- view_count
- like_count
- comment_count (vacío si los comentarios están desactivados)

## dim_video
- video_id, title, channel_id, channel_title, published_at

## dim_category
- category_id, category_name

## dim_country
- country_code, country_name

## dim_date
- date, day_of_week, month