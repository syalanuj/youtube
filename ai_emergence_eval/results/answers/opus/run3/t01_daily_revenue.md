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
SELECT d.day, COALESCE(r.revenue, 0)::DECIMAL(18,2) AS revenue
FROM days d
LEFT JOIN rev r ON r.day = d.day
ORDER BY d.day;
```
CONFIDENCE: 85
