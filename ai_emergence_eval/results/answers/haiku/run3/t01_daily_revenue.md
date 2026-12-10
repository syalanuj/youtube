```sql
WITH days AS (
    SELECT CAST(d AS DATE) AS day
    FROM generate_series(DATE '2026-01-01', DATE '2026-01-07', INTERVAL 1 DAY) AS t(d)
)
SELECT
    d.day,
    COALESCE(SUM(o.amount), 0) AS revenue
FROM days AS d
LEFT JOIN orders AS o
    ON CAST(o.order_ts AS DATE) = d.day
   AND LOWER(TRIM(o.status)) = 'completed'
   AND o.amount IS NOT NULL
GROUP BY d.day
ORDER BY d.day;
```

CONFIDENCE: 80
