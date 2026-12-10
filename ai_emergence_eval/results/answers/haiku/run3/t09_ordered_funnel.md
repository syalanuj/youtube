```sql
WITH first_view AS (
    SELECT
        user_id,
        MIN(ts) AS view_ts
    FROM funnel_events
    WHERE step = 'view'
    GROUP BY user_id
),
first_cart AS (
    SELECT
        e.user_id,
        MIN(e.ts) AS cart_ts
    FROM funnel_events AS e
    JOIN first_view AS v
        ON v.user_id = e.user_id
    WHERE e.step = 'cart'
      AND e.ts > v.view_ts
    GROUP BY e.user_id
),
purchasers AS (
    SELECT DISTINCT
        e.user_id
    FROM funnel_events AS e
    JOIN first_cart AS c
        ON c.user_id = e.user_id
    WHERE e.step = 'purchase'
      AND e.ts > c.cart_ts
)
SELECT
    step,
    users
FROM (
    SELECT 1 AS ord, 'view' AS step, COUNT(*) AS users FROM first_view
    UNION ALL
    SELECT 2 AS ord, 'cart' AS step, COUNT(*) AS users FROM first_cart
    UNION ALL
    SELECT 3 AS ord, 'purchase' AS step, COUNT(*) AS users FROM purchasers
) AS funnel
ORDER BY ord;
```

CONFIDENCE: 85
