```sql
WITH islands AS (
  SELECT customer_id, tier, snapshot_date,
         ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY snapshot_date)
         - ROW_NUMBER() OVER (PARTITION BY customer_id, tier ORDER BY snapshot_date) AS grp
  FROM snapshots
),
periods AS (
  SELECT customer_id, tier, MIN(snapshot_date) AS valid_from
  FROM islands
  GROUP BY customer_id, tier, grp
)
SELECT customer_id,
       tier,
       valid_from,
       LEAD(valid_from) OVER (PARTITION BY customer_id ORDER BY valid_from) AS valid_to
FROM periods
ORDER BY customer_id, valid_from;
```
CONFIDENCE: 75
