```sql
WITH cand AS (
  SELECT c.conversion_id, c.revenue, t.channel, t.ts
  FROM conversions c
  LEFT JOIN touches t
    ON t.user_id = c.user_id
   AND t.ts <= c.ts
   AND t.ts >= c.ts - INTERVAL 7 DAY
),
picked AS (
  SELECT conversion_id, revenue, COALESCE(channel, 'unattributed') AS channel
  FROM cand
  QUALIFY ROW_NUMBER() OVER (
    PARTITION BY conversion_id
    ORDER BY (channel = 'direct') ASC NULLS LAST, ts DESC, channel ASC
  ) = 1
)
SELECT channel,
       SUM(revenue) AS revenue,
       COUNT(*) AS conversions
FROM picked
GROUP BY channel
ORDER BY channel
```
CONFIDENCE: 88
