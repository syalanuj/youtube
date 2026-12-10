```sql
SELECT endpoint,
       round(quantile_cont(latency_ms, 0.5) FILTER (WHERE status_code BETWEEN 200 AND 299), 2) AS p50_ms,
       round(quantile_cont(latency_ms, 0.9) FILTER (WHERE status_code BETWEEN 200 AND 299), 2) AS p90_ms,
       round(avg(CASE WHEN status_code >= 500 THEN 1.0 ELSE 0.0 END), 2) AS error_rate
FROM requests
GROUP BY endpoint
ORDER BY endpoint;
```
CONFIDENCE: 85
