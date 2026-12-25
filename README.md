## Hallazgos preliminares

**Q2. ¿Qué categorías ocupan el top de tendencias en cada país?**
(16 al 22 de diciembre de 2026, MX)

- Música (43%) y Videojuegos (40%) ocupan 83% de los lugares del top de México.
- Solo 8 de las 31 categorías de YouTube aparecieron en la semana.
- En Argentina, Videojuegos supera a Música.

Consulta: [`sql/q2_categoria_por_pais.sql`](sql/q2_categoria_por_pais.sql)

> Datos de 7 días. Los porcentajes cuentan lugares en el top (video × día).

**Q3. ¿Qué categoría genera más comentarios por cada 1,000 vistas?**
(MX, 22 de diciembre de 2026, categorías con 5 videos o más, sin videos con comentarios desactivados)

- Música encabeza con 3.3 comentarios por cada 1,000 vistas, seguida de Personas y blogs (2.8).
- Entretenimiento queda al final con 1.0.

Consulta: [`sql/q3_comentarios_por_mil.sql`](sql/q3_comentarios_por_mil.sql)

## Calidad de datos
- 2026-12-24: sin datos (no se corrió la ingesta). La API no permite recuperar días pasados.