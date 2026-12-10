```sql
SELECT e.user_id,
       CAST((e.ts_utc AT TIME ZONE 'UTC') AT TIME ZONE u.tz AS DATE) AS local_date,
       COUNT(*) AS events
FROM app_events e
JOIN user_tz u ON u.user_id = e.user_id
GROUP BY e.user_id,
         CAST((e.ts_utc AT TIME ZONE 'UTC') AT TIME ZONE u.tz AS DATE)
ORDER BY e.user_id, local_date;
```
CONFIDENCE: 70
