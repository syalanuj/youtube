```sql
WITH gaps AS (
  SELECT user_id, ts,
         ts - LAG(ts) OVER (PARTITION BY user_id ORDER BY ts) AS gap
  FROM events
),
flagged AS (
  SELECT user_id, ts,
         CASE WHEN gap IS NULL OR gap > INTERVAL 30 MINUTE THEN 1 ELSE 0 END AS is_new
  FROM gaps
),
numbered AS (
  SELECT user_id, ts,
         SUM(is_new) OVER (PARTITION BY user_id ORDER BY ts
                           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS session_no
  FROM flagged
)
SELECT user_id, session_no,
       MIN(ts) AS session_start,
       MAX(ts) AS session_end,
       COUNT(*) AS n_events
FROM numbered
GROUP BY user_id, session_no
ORDER BY user_id, session_no;
```
CONFIDENCE: 90
