```sql
WITH days AS (
  SELECT t.ticket_id, t.opened_at, t.resolved_at,
         CAST(u.day AS DATE) AS day
  FROM tickets t,
       UNNEST(generate_series(CAST(CAST(t.opened_at AS DATE) AS TIMESTAMP),
                              CAST(CAST(t.resolved_at AS DATE) AS TIMESTAMP),
                              INTERVAL 1 DAY)) AS u(day)
),
biz AS (
  SELECT d.ticket_id, d.opened_at, d.resolved_at, d.day
  FROM days d
  WHERE ISODOW(d.day) BETWEEN 1 AND 5
    AND NOT EXISTS (SELECT 1 FROM holidays h WHERE h.day = d.day)
),
mins AS (
  SELECT ticket_id,
         GREATEST(
           0,
           EPOCH(LEAST(resolved_at, CAST(day AS TIMESTAMP) + INTERVAL 18 HOUR))
           - EPOCH(GREATEST(opened_at, CAST(day AS TIMESTAMP) + INTERVAL 9 HOUR))
         ) AS secs
  FROM biz
)
SELECT t.ticket_id,
       CAST(FLOOR(COALESCE(SUM(m.secs), 0) / 60) AS INTEGER) AS business_minutes
FROM tickets t
LEFT JOIN mins m ON m.ticket_id = t.ticket_id
GROUP BY t.ticket_id
ORDER BY t.ticket_id
```
CONFIDENCE: 85
