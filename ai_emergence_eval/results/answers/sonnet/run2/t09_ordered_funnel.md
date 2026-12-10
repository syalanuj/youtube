```sql
WITH v AS (
  SELECT user_id, min(ts) AS v_ts FROM funnel_events WHERE step = 'view' GROUP BY user_id
),
c AS (
  SELECT v.user_id, v.v_ts, min(e.ts) AS c_ts
  FROM v
  LEFT JOIN funnel_events e
    ON e.user_id = v.user_id AND e.step = 'cart' AND e.ts > v.v_ts
  GROUP BY v.user_id, v.v_ts
),
p AS (
  SELECT c.user_id, c.c_ts, min(e.ts) AS p_ts
  FROM c
  LEFT JOIN funnel_events e
    ON e.user_id = c.user_id AND e.step = 'purchase' AND c.c_ts IS NOT NULL AND e.ts > c.c_ts
  GROUP BY c.user_id, c.c_ts
)
SELECT 'view' AS step, count(*) AS users FROM p
UNION ALL
SELECT 'cart', count(c_ts) FROM p
UNION ALL
SELECT 'purchase', count(p_ts) FROM p;
```
CONFIDENCE: 85
