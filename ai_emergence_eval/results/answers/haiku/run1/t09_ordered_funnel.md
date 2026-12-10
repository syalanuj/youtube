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
first_purchase AS (
    SELECT e.user_id
    FROM funnel_events e
    JOIN first_cart c ON c.user_id = e.user_id
    WHERE e.step = 'purchase' AND e.ts > c.cart_ts
    GROUP BY e.user_id
),
funnel AS (
    SELECT 'view' AS step, 1 AS ord, COUNT(*) AS users FROM first_view
    UNION ALL
    SELECT 'cart', 2, COUNT(*) FROM first_cart
    UNION ALL
    SELECT 'purchase', 3, COUNT(*) FROM first_purchase
)
SELECT step, users
FROM funnel
ORDER BY ord;
```

CONFIDENCE: 88
