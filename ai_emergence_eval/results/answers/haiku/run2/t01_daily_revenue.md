```sql
WITH days AS (
  SELECT CAST(range AS DATE) AS day
  FROM range(DATE '2026-01-01', DATE '2026-01-08', INTERVAL 1 DAY)
),
rev AS (
  SELECT CAST(order_ts AS DATE) AS day, SUM(amount) AS revenue
  FROM orders
  WHERE LOWER(TRIM(status)) = 'completed'
    AND amount IS NOT NULL
    AND order_ts >= TIMESTAMP '2026-01-01'
    AND order_ts <  TIMESTAMP '2026-01-08'
  GROUP BY 1
)
SELECT d.day,
       COALESCE(r.revenue, 0)::DECIMAL(10,2) AS revenue
FROM days d
LEFT JOIN rev r ON r.day = d.day
ORDER BY d.day;
```
CONFIDENCE: 80
