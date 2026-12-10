```sql
WITH days AS (
  SELECT ticket_id, opened_at, resolved_at,
         UNNEST(generate_series(CAST(CAST(opened_at AS DATE) AS TIMESTAMP),
                                CAST(CAST(resolved_at AS DATE) AS TIMESTAMP),
                                INTERVAL 1 DAY)) AS day_ts
  FROM tickets
  WHERE resolved_at > opened_at
),
biz AS (
  SELECT ticket_id, opened_at, resolved_at, day_ts
  FROM days
  WHERE isodow(day_ts) BETWEEN 1 AND 5
    AND NOT EXISTS (
          SELECT 1 FROM holidays h
          WHERE h.day = CAST(day_ts AS DATE))
)
SELECT t.ticket_id,
       CAST(COALESCE(
              FLOOR(
                SUM(
                  GREATEST(0,
                    epoch(LEAST(b.resolved_at, b.day_ts + INTERVAL 18 HOUR))
                  - epoch(GREATEST(b.opened_at, b.day_ts + INTERVAL 9 HOUR)))
                ) / 60
              ), 0) AS INTEGER) AS business_minutes
FROM tickets t
LEFT JOIN biz b
       ON b.ticket_id = t.ticket_id
GROUP BY t.ticket_id;
```

CONFIDENCE: 65
