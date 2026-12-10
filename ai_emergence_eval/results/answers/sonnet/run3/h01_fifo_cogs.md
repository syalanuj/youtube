```sql
WITH p AS (
  SELECT sku, unit_cost, qty,
         SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id
                        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS pend
  FROM stock_moves
  WHERE kind = 'purchase'
),
p2 AS (
  SELECT sku, unit_cost, pend - qty AS pstart, pend FROM p
),
s AS (
  SELECT move_id, sku, qty,
         SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id
                        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS send
  FROM stock_moves
  WHERE kind = 'sale'
),
s2 AS (
  SELECT move_id, sku, send - qty AS sstart, send FROM s
)
SELECT s2.move_id,
       ROUND(COALESCE(SUM(GREATEST(0, LEAST(p2.pend, s2.send) - GREATEST(p2.pstart, s2.sstart)) * p2.unit_cost), 0), 2) AS cogs
FROM s2
LEFT JOIN p2
  ON p2.sku = s2.sku
 AND p2.pstart < s2.send
 AND p2.pend > s2.sstart
GROUP BY s2.move_id
ORDER BY s2.move_id
```
CONFIDENCE: 90
