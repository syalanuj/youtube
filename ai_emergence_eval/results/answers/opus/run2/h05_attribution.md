```sql
WITH eligible AS (
    SELECT c.conversion_id, t.channel, t.ts
    FROM conversions c
    JOIN touches t
      ON t.user_id = c.user_id
     AND t.ts <= c.ts
     AND t.ts >= c.ts - INTERVAL 7 DAY
),
picked AS (
    SELECT conversion_id, channel
    FROM eligible
    QUALIFY ROW_NUMBER() OVER (
        PARTITION BY conversion_id
        ORDER BY CASE WHEN channel = 'direct' THEN 1 ELSE 0 END,
                 ts DESC,
                 channel ASC
    ) = 1
),
attributed AS (
    SELECT c.conversion_id, c.revenue,
           COALESCE(p.channel, 'unattributed') AS channel
    FROM conversions c
    LEFT JOIN picked p ON p.conversion_id = c.conversion_id
)
SELECT channel,
       SUM(revenue) AS revenue,
       COUNT(*) AS conversions
FROM attributed
GROUP BY channel
ORDER BY channel
```
CONFIDENCE: 85
