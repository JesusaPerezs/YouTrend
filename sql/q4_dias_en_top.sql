WITH por_video AS (
  SELECT video_id,
         COUNT(DISTINCT date) AS dias,
         MIN(date) AS entro,
         MAX(date) AS ultimo_dia
  FROM youtrend.fact_trending
  WHERE country_code = 'MX'
  GROUP BY video_id
)
SELECT ROUND(AVG(dias), 2) AS promedio_dias, COUNT(*) AS videos
FROM por_video
WHERE ultimo_dia < (select max(date) from `youtrend.fact_trending`)
  AND entro > (select min(date)
  from `youtrend-517719.youtrend.fact_trending`)