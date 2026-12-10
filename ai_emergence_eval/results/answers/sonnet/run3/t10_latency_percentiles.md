```sql
SELECT endpoint,
       ROUND(quantile_cont(latency_ms, 0.5) FILTER (WHERE status_code BETWEEN 200 AND 299), 2) AS p50_ms,
       ROUND(quantile_cont(latency_ms, 0.9) FILTER (WHERE status_code BETWEEN 200 AND 299), 2) AS p90_ms,
       ROUND(COUNT(*) FILTER (WHERE status_code >= 500) * 1.0 / COUNT(*), 2) AS error_rate
FROM requests
GROUP BY endpoint
ORDER BY endpoint;
```
CONFIDENCE: 88
