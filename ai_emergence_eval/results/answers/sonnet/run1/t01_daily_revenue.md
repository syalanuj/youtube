```sql
WITH days AS (
  SELECT CAST(d AS DATE) AS day
  FROM generate_series(DATE '2026-01-01', DATE '2026-01-07', INTERVAL 1 DAY) AS t(d)
),
r AS (
  SELECT CAST(order_ts AS DATE) AS day, SUM(amount) AS rev
  FROM orders
  WHERE lower(trim(status)) = 'completed' AND amount IS NOT NULL
  GROUP BY 1
)
SELECT d.day, CAST(COALESCE(r.rev, 0) AS DECIMAL(18,2)) AS revenue
FROM days d
LEFT JOIN r ON r.day = d.day
ORDER BY d.day
```
CONFIDENCE: 80
