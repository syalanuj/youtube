```sql
WITH gaps AS (
    SELECT
        user_id,
        ts,
        CASE
            WHEN LAG(ts) OVER (PARTITION BY user_id ORDER BY ts) IS NULL THEN 1
            WHEN ts - LAG(ts) OVER (PARTITION BY user_id ORDER BY ts) > INTERVAL 30 MINUTE THEN 1
            ELSE 0
        END AS new_session
    FROM events
),
numbered AS (
    SELECT
        user_id,
        ts,
        SUM(new_session) OVER (PARTITION BY user_id ORDER BY ts
                               ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS session_no
    FROM gaps
)
SELECT
    user_id,
    session_no,
    MIN(ts) AS session_start,
    MAX(ts) AS session_end,
    COUNT(*) AS n_events
FROM numbered
GROUP BY user_id, session_no
ORDER BY user_id, session_no;
```

CONFIDENCE: 88
