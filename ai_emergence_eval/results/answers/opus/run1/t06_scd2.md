```sql
WITH flagged AS (
    SELECT customer_id, snapshot_date, tier,
           CASE WHEN LAG(tier) OVER w IS NULL AND ROW_NUMBER() OVER w = 1 THEN 1
                WHEN LAG(tier) OVER w IS DISTINCT FROM tier THEN 1
                ELSE 0 END AS chg
    FROM snapshots
    WINDOW w AS (PARTITION BY customer_id ORDER BY snapshot_date)
),
grp AS (
    SELECT customer_id, snapshot_date, tier,
           SUM(chg) OVER (PARTITION BY customer_id ORDER BY snapshot_date
                          ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS g
    FROM flagged
),
periods AS (
    SELECT customer_id, g, ANY_VALUE(tier) AS tier, MIN(snapshot_date) AS valid_from
    FROM grp
    GROUP BY customer_id, g
)
SELECT customer_id, tier, valid_from,
       LEAD(valid_from) OVER (PARTITION BY customer_id ORDER BY valid_from) AS valid_to
FROM periods
ORDER BY customer_id, valid_from;
```
CONFIDENCE: 85
