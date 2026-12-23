-- Q2: ¿Qué porcentaje del top de cada país pertenece a cada categoría?
-- Cuenta lugares en el top (video x día), sumando todos los días cargados.
SELECT
  f.country_code,
  c.category_name,
  COUNT(*) AS videos,
  ROUND(100 * COUNT(*) / SUM(COUNT(*)) OVER (PARTITION BY f.country_code), 1) AS pct
FROM youtrend.fact_trending AS f
JOIN youtrend.dim_category AS c
  ON f.category_id = c.category_id
GROUP BY f.country_code, c.category_name
ORDER BY f.country_code, videos DESC;