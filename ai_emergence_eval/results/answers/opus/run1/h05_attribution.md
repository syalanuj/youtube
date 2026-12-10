```sql
WITH cand AS (
  SELECT c.conversion_id, c.revenue, t.channel, t.ts AS touch_ts
  FROM conversions c
  LEFT JOIN touches t
    ON t.user_id = c.user_id
   AND t.ts <= c.ts
   AND t.ts >= c.ts - INTERVAL 7 DAY
   AND t.channel IS NOT NULL
),
picked AS (
  SELECT conversion_id, revenue,
         COALESCE(channel, 'unattributed') AS channel
  FROM cand
  QUALIFY ROW_NUMBER() OVER (
            PARTITION BY conversion_id
            ORDER BY CASE WHEN channel IS NULL THEN 2
                          WHEN channel = 'direct' THEN 1
                          ELSE 0 END,
                     touch_ts DESC NULLS LAST,
                     channel ASC) = 1
)
SELECT channel,
       SUM(revenue) AS revenue,
       COUNT(*) AS conversions
FROM picked
GROUP BY channel
ORDER BY channel
```
CONFIDENCE: 82
