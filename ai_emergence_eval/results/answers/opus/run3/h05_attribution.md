```sql
WITH eligible AS (
  SELECT c.conversion_id, t.channel,
         ROW_NUMBER() OVER (
           PARTITION BY c.conversion_id
           ORDER BY CASE WHEN t.channel = 'direct' THEN 1 ELSE 0 END,
                    t.ts DESC,
                    t.channel ASC
         ) AS rn
  FROM conversions c
  JOIN touches t
    ON t.user_id = c.user_id
   AND t.ts <= c.ts
   AND t.ts >= c.ts - INTERVAL 7 DAY
),
attributed AS (
  SELECT c.conversion_id, c.revenue,
         COALESCE(e.channel, 'unattributed') AS channel
  FROM conversions c
  LEFT JOIN eligible e
    ON e.conversion_id = c.conversion_id AND e.rn = 1
)
SELECT channel,
       SUM(revenue) AS revenue,
       COUNT(*) AS conversions
FROM attributed
GROUP BY channel
ORDER BY channel
```
CONFIDENCE: 85
