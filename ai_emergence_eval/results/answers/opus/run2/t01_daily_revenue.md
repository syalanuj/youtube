```sql
WITH days AS (
    SELECT CAST(d AS DATE) AS day
    FROM generate_series(DATE '2026-01-01', DATE '2026-01-07', INTERVAL 1 DAY) AS t(d)
),
rev AS (
    SELECT CAST(order_ts AS DATE) AS day, SUM(amount) AS revenue
    FROM orders
    WHERE lower(trim(status)) = 'completed'
      AND amount IS NOT NULL
      AND order_ts >= TIMESTAMP '2026-01-01 00:00:00'
      AND order_ts <  TIMESTAMP '2026-01-08 00:00:00'
    GROUP BY 1
)
SELECT days.day,
       COALESCE(rev.revenue, CAST(0 AS DECIMAL(18,2))) AS revenue
FROM days
LEFT JOIN rev ON rev.day = days.day
ORDER BY days.day;
```
CONFIDENCE: 85
