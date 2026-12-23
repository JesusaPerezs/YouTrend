-- Q3: ¿Qué categoría tiene más comentarios por cada 1,000 vistas?
SELECT ROUND(SUM(f.comment_count) / SUM(f.view_count) * 1000, 2) AS comentarios_por_mil, category_name, COUNT(*) AS videos
FROM `youtrend-517719.youtrend.fact_trending` f
join `youtrend.dim_category` c
  on f.category_id = c.category_id
WHERE f.country_code = 'MX'
  AND f.date = '2026-12-22'
  AND f.comment_count IS NOT NULL
group by category_name
HAVING COUNT(*) >= 5
order by comentarios_por_mil desc