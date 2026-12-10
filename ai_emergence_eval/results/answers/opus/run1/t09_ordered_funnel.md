```sql
WITH e AS (
    SELECT user_id, ts, lower(trim(step)) AS step
    FROM funnel_events
    WHERE user_id IS NOT NULL AND ts IS NOT NULL
),
first_view AS (
    SELECT user_id, MIN(ts) AS view_ts
    FROM e WHERE step = 'view'
    GROUP BY user_id
),
first_cart AS (
    SELECT c.user_id, MIN(c.ts) AS cart_ts
    FROM e c
    JOIN first_view v ON v.user_id = c.user_id AND c.ts > v.view_ts
    WHERE c.step = 'cart'
    GROUP BY c.user_id
),
purchasers AS (
    SELECT DISTINCT p.user_id
    FROM e p
    JOIN first_cart c ON c.user_id = p.user_id AND p.ts > c.cart_ts
    WHERE p.step = 'purchase'
)
SELECT step, users FROM (
    SELECT 1 AS ord, 'view' AS step, (SELECT COUNT(*) FROM first_view) AS users
    UNION ALL
    SELECT 2, 'cart', (SELECT COUNT(*) FROM first_cart)
    UNION ALL
    SELECT 3, 'purchase', (SELECT COUNT(*) FROM purchasers)
) t
ORDER BY ord;
```
CONFIDENCE: 80
