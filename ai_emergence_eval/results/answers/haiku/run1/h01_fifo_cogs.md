```sql
WITH purchases AS (
    SELECT
        sku,
        move_id,
        unit_cost,
        COALESCE(SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id
                                ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING), 0) AS lo,
        SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id
                       ROWS UNBOUNDED PRECEDING) AS hi
    FROM stock_moves
    WHERE kind = 'purchase'
),
sales AS (
    SELECT
        sku,
        move_id,
        COALESCE(SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id
                                ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING), 0) AS lo,
        SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id
                       ROWS UNBOUNDED PRECEDING) AS hi
    FROM stock_moves
    WHERE kind = 'sale'
)
SELECT
    s.move_id,
    ROUND(COALESCE(SUM(
        (LEAST(s.hi, p.hi) - GREATEST(s.lo, p.lo)) * p.unit_cost
    ), 0), 2) AS cogs
FROM sales s
LEFT JOIN purchases p
    ON p.sku = s.sku
   AND s.lo < p.hi
   AND p.lo < s.hi
GROUP BY s.move_id
ORDER BY s.move_id;
```

CONFIDENCE: 80
