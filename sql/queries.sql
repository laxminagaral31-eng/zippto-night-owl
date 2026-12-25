-- Zippto Night Owl SQL
-- Q3 Night share
SELECT AVG(CASE WHEN EXTRACT(HOUR FROM ist) < 4 THEN 1 ELSE 0 END) * 100 AS night_pct
FROM orders WHERE status = 'DELIVERED' AND ist >= '2026-09-28';

-- Q2 Net GMV by city
SELECT city2, SUM(gmv) AS net_gmv
FROM orders
WHERE ist >= '2026-09-28' AND status IN ('DELIVERED', 'REFUNDED')
GROUP BY city2 ORDER BY net_gmv DESC;

-- Q4 AOV day vs night
SELECT CASE WHEN EXTRACT(HOUR FROM ist) < 4 THEN 'Night' ELSE 'Day' END AS slot,
AVG(gmv) AS aov
FROM orders WHERE status = 'DELIVERED' AND ist >= '2026-09-28'
GROUP BY slot;
