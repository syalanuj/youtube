```sql
WITH lagged AS (
    SELECT customer_id,
           snapshot_date,
           tier,
           LAG(tier) OVER (PARTITION BY customer_id ORDER BY snapshot_date) AS prev_tier,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY snapshot_date) AS rn
    FROM snapshots
),
flagged AS (
    SELECT customer_id,
           snapshot_date,
           tier,
           CASE WHEN rn = 1 OR tier IS DISTINCT FROM prev_tier THEN 1 ELSE 0 END AS is_change
    FROM lagged
),
grouped AS (
    SELECT customer_id,
           snapshot_date,
           tier,
           SUM(is_change) OVER (
               PARTITION BY customer_id
               ORDER BY snapshot_date
               ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
           ) AS grp
    FROM flagged
),
periods AS (
    SELECT customer_id,
           grp,
           ANY_VALUE(tier) AS tier,
           MIN(snapshot_date) AS valid_from
    FROM grouped
    GROUP BY customer_id, grp
)
SELECT customer_id,
       tier,
       valid_from,
       LEAD(valid_from) OVER (PARTITION BY customer_id ORDER BY valid_from) AS valid_to
FROM periods
ORDER BY customer_id, valid_from;
```
CONFIDENCE: 85
