```sql
WITH flagged AS (
  SELECT customer_id, tier, snapshot_date,
         CASE WHEN LAG(tier) OVER (PARTITION BY customer_id ORDER BY snapshot_date) IS NOT DISTINCT FROM tier
                AND LAG(snapshot_date) OVER (PARTITION BY customer_id ORDER BY snapshot_date) IS NOT NULL
              THEN 0 ELSE 1 END AS is_new
  FROM snapshots
),
grouped AS (
  SELECT *,
         SUM(is_new) OVER (PARTITION BY customer_id ORDER BY snapshot_date
                           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS grp
  FROM flagged
),
periods AS (
  SELECT customer_id, tier, grp, MIN(snapshot_date) AS valid_from
  FROM grouped
  GROUP BY customer_id, tier, grp
)
SELECT customer_id, tier, valid_from,
       LEAD(valid_from) OVER (PARTITION BY customer_id ORDER BY valid_from) AS valid_to
FROM periods
ORDER BY customer_id, valid_from;
```
CONFIDENCE: 88
