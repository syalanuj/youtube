```sql
WITH days AS (
    SELECT CAST(d AS DATE) AS day
    FROM generate_series(DATE '2026-01-01', DATE '2026-01-07', INTERVAL 1 DAY) AS t(d)
),
daily_revenue AS (
    SELECT
        CAST(order_ts AS DATE) AS day,
        SUM(amount) AS revenue
    FROM orders
    WHERE LOWER(TRIM(status)) = 'completed'
      AND amount IS NOT NULL
      AND CAST(order_ts AS DATE) BETWEEN DATE '2026-01-01' AND DATE '2026-01-07'
    GROUP BY 1
)
SELECT
    d.day,
    COALESCE(r.revenue, 0) AS revenue
FROM days d
LEFT JOIN daily_revenue r ON r.day = d.day
ORDER BY d.day ASC;
```

CONFIDENCE: 80
