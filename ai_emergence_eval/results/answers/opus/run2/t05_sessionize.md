```sql
WITH lagged AS (
    SELECT user_id,
           ts,
           LAG(ts) OVER (PARTITION BY user_id ORDER BY ts) AS prev_ts
    FROM events
),
flagged AS (
    SELECT user_id,
           ts,
           CASE WHEN prev_ts IS NULL OR ts - prev_ts > INTERVAL 30 MINUTE THEN 1 ELSE 0 END AS new_session
    FROM lagged
),
numbered AS (
    SELECT user_id,
           ts,
           SUM(new_session) OVER (
               PARTITION BY user_id
               ORDER BY ts
               ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
           ) AS session_no
    FROM flagged
)
SELECT user_id,
       CAST(session_no AS INTEGER) AS session_no,
       MIN(ts) AS session_start,
       MAX(ts) AS session_end,
       COUNT(*) AS n_events
FROM numbered
GROUP BY user_id, session_no
ORDER BY user_id, session_no;
```
CONFIDENCE: 87
