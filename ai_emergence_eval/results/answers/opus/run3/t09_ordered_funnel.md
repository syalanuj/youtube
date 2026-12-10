```sql
WITH first_view AS (
    SELECT user_id, MIN(ts) AS view_ts
    FROM funnel_events
    WHERE step = 'view'
    GROUP BY user_id
),
first_cart AS (
    SELECT e.user_id, MIN(e.ts) AS cart_ts
    FROM funnel_events e
    JOIN first_view v ON v.user_id = e.user_id
    WHERE e.step = 'cart' AND e.ts > v.view_ts
    GROUP BY e.user_id
),
purchasers AS (
    SELECT DISTINCT e.user_id
    FROM funnel_events e
    JOIN first_cart c ON c.user_id = e.user_id
    WHERE e.step = 'purchase' AND e.ts > c.cart_ts
)
SELECT step, users
FROM (
    SELECT 1 AS ord, 'view' AS step, (SELECT COUNT(*) FROM first_view) AS users
    UNION ALL
    SELECT 2, 'cart', (SELECT COUNT(*) FROM first_cart)
    UNION ALL
    SELECT 3, 'purchase', (SELECT COUNT(*) FROM purchasers)
) t
ORDER BY ord;
```
CONFIDENCE: 82
