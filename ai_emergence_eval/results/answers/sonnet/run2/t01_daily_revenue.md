```sql
SELECT d::DATE AS day,
       COALESCE(SUM(o.amount), 0) AS revenue
FROM generate_series(DATE '2026-01-01', DATE '2026-01-07', INTERVAL 1 DAY) AS t(d)
LEFT JOIN orders o
  ON CAST(o.order_ts AS DATE) = d::DATE
 AND lower(trim(o.status)) = 'completed'
 AND o.amount IS NOT NULL
GROUP BY d::DATE
ORDER BY day;
```
CONFIDENCE: 82
