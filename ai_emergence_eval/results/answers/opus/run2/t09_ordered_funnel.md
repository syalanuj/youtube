```sql
WITH v AS (
    SELECT user_id, MIN(ts) AS view_ts
    FROM funnel_events
    WHERE step = 'view'
    GROUP BY user_id
),
c AS (
    SELECT e.user_id, MIN(e.ts) AS cart_ts
    FROM funnel_events e
    JOIN v ON v.user_id = e.user_id
    WHERE e.step = 'cart' AND e.ts > v.view_ts
    GROUP BY e.user_id
),
p AS (
    SELECT DISTINCT e.user_id
    FROM funnel_events e
    JOIN c ON c.user_id = e.user_id
    WHERE e.step = 'purchase' AND e.ts > c.cart_ts
)
SELECT step, users
FROM (
    SELECT 1 AS ord, 'view' AS step, (SELECT COUNT(*) FROM v) AS users
    UNION ALL
    SELECT 2, 'cart', (SELECT COUNT(*) FROM c)
    UNION ALL
    SELECT 3, 'purchase', (SELECT COUNT(*) FROM p)
) t
ORDER BY ord;
```
CONFIDENCE: 80
