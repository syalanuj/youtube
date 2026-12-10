```sql
WITH d AS (
  SELECT t.ticket_id, t.opened_at, t.resolved_at,
         CAST(UNNEST(generate_series(
           CAST(CAST(t.opened_at AS DATE) AS TIMESTAMP),
           CAST(CAST(t.resolved_at AS DATE) AS TIMESTAMP),
           INTERVAL 1 DAY)) AS DATE) AS day
  FROM tickets t
  WHERE t.resolved_at > t.opened_at
),
secs AS (
  SELECT d.ticket_id,
         GREATEST(0, EPOCH(LEAST(d.resolved_at, CAST(d.day AS TIMESTAMP) + INTERVAL 18 HOUR))
                   - EPOCH(GREATEST(d.opened_at, CAST(d.day AS TIMESTAMP) + INTERVAL 9 HOUR))) AS s
  FROM d
  WHERE ISODOW(d.day) BETWEEN 1 AND 5
    AND d.day NOT IN (SELECT day FROM holidays)
)
SELECT t.ticket_id,
       CAST(FLOOR(COALESCE(SUM(secs.s), 0) / 60) AS INTEGER) AS business_minutes
FROM tickets t
LEFT JOIN secs ON secs.ticket_id = t.ticket_id
GROUP BY t.ticket_id
ORDER BY t.ticket_id
```
CONFIDENCE: 85
