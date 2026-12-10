```sql
WITH days AS (
  SELECT t.ticket_id, t.opened_at, t.resolved_at,
         CAST(UNNEST(generate_series(CAST(CAST(t.opened_at AS DATE) AS TIMESTAMP),
                                     CAST(CAST(t.resolved_at AS DATE) AS TIMESTAMP),
                                     INTERVAL 1 DAY)) AS DATE) AS d
  FROM tickets t
  WHERE t.resolved_at IS NOT NULL AND t.resolved_at > t.opened_at
),
biz AS (
  SELECT ticket_id, opened_at, resolved_at,
         CAST(d AS TIMESTAMP) + INTERVAL 9 HOUR AS bstart,
         CAST(d AS TIMESTAMP) + INTERVAL 18 HOUR AS bend
  FROM days
  WHERE isodow(d) <= 5
    AND d NOT IN (SELECT day FROM holidays WHERE day IS NOT NULL)
),
overlap AS (
  SELECT ticket_id,
         SUM(GREATEST(0, epoch(LEAST(bend, resolved_at)) - epoch(GREATEST(bstart, opened_at)))) AS secs
  FROM biz
  GROUP BY ticket_id
)
SELECT t.ticket_id,
       CAST(FLOOR(COALESCE(o.secs, 0) / 60) AS BIGINT) AS business_minutes
FROM tickets t
LEFT JOIN overlap o ON o.ticket_id = t.ticket_id
ORDER BY t.ticket_id
```
CONFIDENCE: 75
