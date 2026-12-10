```sql
WITH days AS (
  SELECT t.ticket_id, t.opened_at, t.resolved_at,
         CAST(unnest(generate_series(CAST(CAST(t.opened_at AS DATE) AS TIMESTAMP),
                                     CAST(CAST(t.resolved_at AS DATE) AS TIMESTAMP),
                                     INTERVAL 1 DAY)) AS DATE) AS d
  FROM tickets t
  WHERE t.opened_at IS NOT NULL
    AND t.resolved_at IS NOT NULL
    AND t.resolved_at > t.opened_at
),
windows AS (
  SELECT ticket_id,
         GREATEST(opened_at, CAST(d AS TIMESTAMP) + INTERVAL 9 HOUR) AS lo,
         LEAST(resolved_at, CAST(d AS TIMESTAMP) + INTERVAL 18 HOUR) AS hi
  FROM days
  WHERE ISODOW(d) BETWEEN 1 AND 5
    AND d NOT IN (SELECT day FROM holidays WHERE day IS NOT NULL)
),
secs AS (
  SELECT ticket_id,
         SUM(CASE WHEN hi > lo THEN EPOCH(hi) - EPOCH(lo) ELSE 0 END) AS s
  FROM windows
  GROUP BY ticket_id
)
SELECT t.ticket_id,
       CASE WHEN t.resolved_at IS NULL OR t.opened_at IS NULL THEN NULL
            ELSE CAST(FLOOR(COALESCE(s.s, 0) / 60) AS INTEGER)
       END AS business_minutes
FROM tickets t
LEFT JOIN secs s ON s.ticket_id = t.ticket_id
ORDER BY t.ticket_id
```
CONFIDENCE: 78
