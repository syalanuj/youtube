```sql
WITH p AS (
  SELECT sku, unit_cost,
         SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS e,
         qty
  FROM stock_moves
  WHERE kind = 'purchase'
),
p2 AS (
  SELECT sku, unit_cost, e - qty AS s, e FROM p
),
s AS (
  SELECT move_id, sku, qty,
         SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS e
  FROM stock_moves
  WHERE kind = 'sale'
),
s2 AS (
  SELECT move_id, sku, e - qty AS s, e FROM s
)
SELECT s2.move_id,
       ROUND(COALESCE(SUM(GREATEST(0, LEAST(s2.e, p2.e) - GREATEST(s2.s, p2.s)) * p2.unit_cost), 0), 2) AS cogs
FROM s2
LEFT JOIN p2
  ON p2.sku = s2.sku AND p2.s < s2.e AND s2.s < p2.e
GROUP BY s2.move_id
ORDER BY s2.move_id
```
CONFIDENCE: 90
