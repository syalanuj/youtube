```sql
WITH p AS (
  SELECT sku, unit_cost,
         SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) - qty AS s,
         SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS e
  FROM stock_moves
  WHERE kind = 'purchase'
),
sl AS (
  SELECT move_id, sku,
         SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) - qty AS s,
         SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS e
  FROM stock_moves
  WHERE kind = 'sale'
)
SELECT sl.move_id,
       ROUND(COALESCE(SUM(CAST(LEAST(p.e, sl.e) - GREATEST(p.s, sl.s) AS DECIMAL(38,2)) * p.unit_cost), 0), 2) AS cogs
FROM sl
LEFT JOIN p
  ON p.sku = sl.sku
 AND p.s < sl.e
 AND p.e > sl.s
GROUP BY sl.move_id
ORDER BY sl.move_id
```
CONFIDENCE: 85
