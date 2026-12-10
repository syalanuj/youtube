```sql
SELECT e.user_id,
       CAST(timezone(u.tz, timezone('UTC', e.ts_utc)) AS DATE) AS local_date,
       COUNT(*) AS events
FROM app_events e
JOIN user_tz u ON u.user_id = e.user_id
WHERE e.ts_utc IS NOT NULL
GROUP BY 1, 2
ORDER BY 1, 2;
```
CONFIDENCE: 78
