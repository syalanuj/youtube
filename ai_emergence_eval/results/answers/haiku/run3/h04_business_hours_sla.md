```sql
WITH days AS (
    SELECT
        t.ticket_id,
        t.opened_at,
        t.resolved_at,
        CAST(d AS DATE) AS dy
    FROM tickets t,
         UNNEST(generate_series(
             CAST(CAST(t.opened_at AS DATE) AS TIMESTAMP),
             CAST(CAST(t.resolved_at AS DATE) AS TIMESTAMP),
             INTERVAL 1 DAY
         )) AS u(d)
),
win AS (
    SELECT
        ticket_id,
        opened_at,
        resolved_at,
        CAST(dy AS TIMESTAMP) + TIME '09:00' AS wstart,
        CAST(dy AS TIMESTAMP) + TIME '18:00' AS wend
    FROM days
    WHERE ISODOW(dy) BETWEEN 1 AND 5
      AND dy NOT IN (SELECT h.day FROM holidays h WHERE h.day IS NOT NULL)
),
secs AS (
    SELECT
        ticket_id,
        SUM(
            GREATEST(
                0,
                EPOCH(LEAST(wend, resolved_at)) - EPOCH(GREATEST(wstart, opened_at))
            )
        ) AS total_secs
    FROM win
    GROUP BY ticket_id
)
SELECT
    t.ticket_id,
    CAST(FLOOR(COALESCE(s.total_secs, 0) / 60) AS INTEGER) AS business_minutes
FROM tickets t
LEFT JOIN secs s
  ON s.ticket_id = t.ticket_id;
```

CONFIDENCE: 72
