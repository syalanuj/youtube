```sql
WITH v AS (
  SELECT user_id, MIN(ts) AS view_ts
  FROM funnel_events WHERE step = 'view' GROUP BY user_id
),
c AS (
  SELECT v.user_id, MIN(e.ts) AS cart_ts
  FROM v
  JOIN funnel_events e ON e.user_id = v.user_id AND e.step = 'cart' AND e.ts > v.view_ts
  GROUP BY v.user_id
),
p AS (
  SELECT c.user_id, MIN(e.ts) AS purchase_ts
  FROM c
  JOIN funnel_events e ON e.user_id = c.user_id AND e.step = 'purchase' AND e.ts > c.cart_ts
  GROUP BY c.user_id
)
SELECT 'view' AS step, COUNT(*) AS users FROM v
UNION ALL
SELECT 'cart', COUNT(*) FROM c
UNION ALL
SELECT 'purchase', COUNT(*) FROM p;
```
CONFIDENCE: 85
