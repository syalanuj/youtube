```sql
WITH ranked AS (
  SELECT c.conversion_id,
         c.revenue,
         t.channel,
         ROW_NUMBER() OVER (
           PARTITION BY c.conversion_id
           ORDER BY CASE
                      WHEN t.channel IS NULL THEN 2
                      WHEN t.channel = 'direct' THEN 1
                      ELSE 0
                    END,
                    t.ts DESC,
                    t.channel ASC
         ) AS rn
  FROM conversions c
  LEFT JOIN touches t
         ON t.user_id = c.user_id
        AND t.ts <= c.ts
        AND t.ts >= c.ts - INTERVAL 7 DAY
),
attributed AS (
  SELECT conversion_id,
         revenue,
         COALESCE(channel, 'unattributed') AS channel
  FROM ranked
  WHERE rn = 1
)
SELECT channel,
       SUM(revenue) AS revenue,
       COUNT(*)     AS conversions
FROM attributed
GROUP BY channel
ORDER BY channel;
```

CONFIDENCE: 85
