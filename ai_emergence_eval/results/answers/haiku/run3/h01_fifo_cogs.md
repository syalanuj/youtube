```sql
WITH moves AS (
    SELECT
        move_id,
        sku,
        kind,
        qty,
        unit_cost,
        SUM(CASE WHEN kind = 'purchase' THEN qty ELSE 0 END)
            OVER w AS p_cum,
        SUM(CASE WHEN kind = 'sale' THEN qty ELSE 0 END)
            OVER w AS s_cum
    FROM stock_moves
    WINDOW w AS (
        PARTITION BY sku
        ORDER BY ts, move_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    )
),
lots AS (
    SELECT
        sku,
        p_cum - qty AS lstart,
        p_cum       AS lend,
        unit_cost
    FROM moves
    WHERE kind = 'purchase'
),
sales AS (
    SELECT
        move_id,
        sku,
        s_cum - qty AS sstart,
        s_cum       AS send
    FROM moves
    WHERE kind = 'sale'
)
SELECT
    s.move_id,
    ROUND(COALESCE(SUM((LEAST(s.send, l.lend) - GREATEST(s.sstart, l.lstart)) * l.unit_cost), 0), 2) AS cogs
FROM sales s
LEFT JOIN lots l
    ON s.sku = l.sku
   AND l.lstart < s.send
   AND l.lend > s.sstart
GROUP BY s.move_id;
```

CONFIDENCE: 85
