```sql
WITH l AS (
  SELECT customer_id, tier, snapshot_date,
         lag(tier) OVER (PARTITION BY customer_id ORDER BY snapshot_date) AS prev_tier
  FROM snapshots
),
starts AS (
  SELECT customer_id, tier, snapshot_date AS valid_from
  FROM l
  WHERE prev_tier IS NULL OR prev_tier IS DISTINCT FROM tier
)
SELECT customer_id, tier, valid_from,
       lead(valid_from) OVER (PARTITION BY customer_id ORDER BY valid_from) AS valid_to
FROM starts
ORDER BY customer_id, valid_from
```
CONFIDENCE: 85
