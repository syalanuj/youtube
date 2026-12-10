```sql
WITH changes AS (
    SELECT
        customer_id,
        tier,
        snapshot_date,
        CASE
            WHEN LAG(tier) OVER (PARTITION BY customer_id ORDER BY snapshot_date) IS NULL THEN 1
            WHEN LAG(tier) OVER (PARTITION BY customer_id ORDER BY snapshot_date) <> tier THEN 1
            ELSE 0
        END AS starts_period
    FROM snapshots
),
periods_numbered AS (
    SELECT
        customer_id,
        tier,
        snapshot_date,
        SUM(starts_period) OVER (PARTITION BY customer_id ORDER BY snapshot_date
                                 ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS period_no
    FROM changes
),
periods AS (
    SELECT
        customer_id,
        tier,
        period_no,
        MIN(snapshot_date) AS valid_from
    FROM periods_numbered
    GROUP BY customer_id, tier, period_no
)
SELECT
    customer_id,
    tier,
    valid_from,
    LEAD(valid_from) OVER (PARTITION BY customer_id ORDER BY valid_from) AS valid_to
FROM periods
ORDER BY customer_id, valid_from;
```

CONFIDENCE: 85
