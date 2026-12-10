```sql
WITH with_prev AS (
    SELECT
        customer_id,
        tier,
        snapshot_date,
        LAG(tier) OVER (PARTITION BY customer_id ORDER BY snapshot_date) AS prev_tier
    FROM snapshots
),
flagged AS (
    SELECT
        customer_id,
        tier,
        snapshot_date,
        CASE WHEN prev_tier IS NULL OR prev_tier IS DISTINCT FROM tier THEN 1 ELSE 0 END AS new_period
    FROM with_prev
),
periods AS (
    SELECT
        customer_id,
        tier,
        snapshot_date,
        SUM(new_period) OVER (
            PARTITION BY customer_id
            ORDER BY snapshot_date
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) AS period_no
    FROM flagged
),
spans AS (
    SELECT
        customer_id,
        tier,
        MIN(snapshot_date) AS valid_from
    FROM periods
    GROUP BY customer_id, tier, period_no
)
SELECT
    customer_id,
    tier,
    valid_from,
    LEAD(valid_from) OVER (PARTITION BY customer_id ORDER BY valid_from) AS valid_to
FROM spans
ORDER BY customer_id, valid_from;
```

CONFIDENCE: 80
