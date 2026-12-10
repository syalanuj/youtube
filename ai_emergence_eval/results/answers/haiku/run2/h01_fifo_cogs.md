```sql
WITH purchases AS (
  SELECT sku, move_id, unit_cost, qty,
         SUM(qty) OVER w - qty AS lo,
         SUM(qty) OVER w       AS hi
  FROM stock_moves
  WHERE kind = 'purchase'
  WINDOW w AS (PARTITION BY sku ORDER BY ts, move_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)
),
sales AS (
  SELECT sku, move_id, qty,
         SUM(qty) OVER w - qty AS lo,
         SUM(qty) OVER w       AS hi
  FROM stock_moves
  WHERE kind = 'sale'
  WINDOW w AS (PARTITION BY sku ORDER BY ts, move_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)
)
SELECT s.move_id,
       ROUND(COALESCE(SUM(GREATEST(0, LEAST(s.hi, p.hi) - GREATEST(s.lo, p.lo)) * p.unit_cost), 0), 2) AS cogs
FROM sales s
LEFT JOIN purchases p
       ON p.sku = s.sku
      AND p.lo < s.hi
      AND s.lo < p.hi
GROUP BY s.move_id;
```

CONFIDENCE: 80
