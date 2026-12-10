```sql
WITH ordered AS (
    SELECT
        move_id, sku, ts, kind, qty, unit_cost,
        SUM(CASE WHEN kind = 'purchase' THEN qty ELSE 0 END)
            OVER (PARTITION BY sku ORDER BY ts, move_id
                  ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS p_cum,
        SUM(CASE WHEN kind = 'sale' THEN qty ELSE 0 END)
            OVER (PARTITION BY sku ORDER BY ts, move_id
                  ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS s_cum
    FROM stock_moves
),
purchases AS (
    SELECT sku, unit_cost, p_cum - qty AS p_start, p_cum AS p_end
    FROM ordered
    WHERE kind = 'purchase'
),
sales AS (
    SELECT move_id, sku, s_cum - qty AS s_start, s_cum AS s_end
    FROM ordered
    WHERE kind = 'sale'
)
SELECT
    s.move_id,
    ROUND(COALESCE(SUM(
        (LEAST(p.p_end, s.s_end) - GREATEST(p.p_start, s.s_start)) * p.unit_cost
    ), 0), 2) AS cogs
FROM sales s
LEFT JOIN purchases p
    ON p.sku = s.sku
   AND p.p_start < s.s_end
   AND p.p_end > s.s_start
GROUP BY s.move_id
ORDER BY s.move_id
```
CONFIDENCE: 85
