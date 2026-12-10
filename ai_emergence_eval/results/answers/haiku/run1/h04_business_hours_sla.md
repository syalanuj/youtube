```sql
WITH ticket_days AS (
    SELECT
        t.ticket_id,
        t.opened_at,
        t.resolved_at,
        CAST(g.d AS DATE) AS day
    FROM tickets t,
         UNNEST(generate_series(CAST(t.opened_at AS DATE),
                                CAST(t.resolved_at AS DATE),
                                INTERVAL 1 DAY)) AS g(d)
),
business_windows AS (
    SELECT
        ticket_id,
        opened_at,
        resolved_at,
        CAST(day AS TIMESTAMP) + TIME '09:00' AS win_start,
        CAST(day AS TIMESTAMP) + TIME '18:00' AS win_end
    FROM ticket_days
    WHERE ISODOW(day) BETWEEN 1 AND 5
      AND day NOT IN (SELECT h.day FROM holidays h WHERE h.day IS NOT NULL)
),
per_window AS (
    SELECT
        ticket_id,
        GREATEST(0,
            EPOCH(LEAST(resolved_at, win_end)) - EPOCH(GREATEST(opened_at, win_start))
        ) AS seconds
    FROM business_windows
)
SELECT
    t.ticket_id,
    CAST(FLOOR(COALESCE(SUM(pw.seconds), 0) / 60) AS INTEGER) AS business_minutes
FROM tickets t
LEFT JOIN per_window pw ON pw.ticket_id = t.ticket_id
GROUP BY t.ticket_id
ORDER BY t.ticket_id;
```

CONFIDENCE: 60
