```sql
WITH p AS (
  SELECT sku, unit_cost,
         SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id
                        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) - qty AS lo,
         SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id
                        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS hi
  FROM stock_moves
  WHERE kind = 'purchase'
),
s AS (
  SELECT move_id, sku,
         SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id
                        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) - qty AS lo,
         SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id
                        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS hi
  FROM stock_moves
  WHERE kind = 'sale'
)
SELECT s.move_id,
       ROUND(COALESCE(SUM((LEAST(s.hi, p.hi) - GREATEST(s.lo, p.lo)) * p.unit_cost), 0), 2) AS cogs
FROM s
LEFT JOIN p
  ON p.sku = s.sku
 AND p.lo < s.hi
 AND p.hi > s.lo
GROUP BY s.move_id
ORDER BY s.move_id
```
CONFIDENCE: 85
