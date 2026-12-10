```sql
WITH d AS (
  SELECT DISTINCT snapshot_date, customer_id, tier FROM snapshots
),
f AS (
  SELECT *,
         CASE WHEN lag(tier) OVER (PARTITION BY customer_id ORDER BY snapshot_date) IS NOT DISTINCT FROM tier
                   AND lag(snapshot_date) OVER (PARTITION BY customer_id ORDER BY snapshot_date) IS NOT NULL
              THEN 0 ELSE 1 END AS chg
  FROM d
),
g AS (
  SELECT *,
         sum(chg) OVER (PARTITION BY customer_id ORDER BY snapshot_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS grp
  FROM f
),
p AS (
  SELECT customer_id, tier, grp, min(snapshot_date) AS valid_from
  FROM g
  GROUP BY customer_id, tier, grp
)
SELECT customer_id,
       tier,
       valid_from,
       lead(valid_from) OVER (PARTITION BY customer_id ORDER BY valid_from) AS valid_to
FROM p
ORDER BY customer_id, valid_from;
```
CONFIDENCE: 85
