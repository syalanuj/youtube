```sql
WITH base AS (
    SELECT conversion_id, user_id, ts, revenue
    FROM conversions
),
non_direct AS (
    SELECT b.conversion_id, t.channel
    FROM base b
    JOIN touches t
      ON t.user_id = b.user_id
     AND t.ts <= b.ts
     AND t.ts >= b.ts - INTERVAL 7 DAY
     AND t.channel <> 'direct'
    QUALIFY ROW_NUMBER() OVER (
        PARTITION BY b.conversion_id
        ORDER BY t.ts DESC, t.channel ASC
    ) = 1
),
direct_only AS (
    SELECT DISTINCT b.conversion_id, 'direct' AS channel
    FROM base b
    JOIN touches t
      ON t.user_id = b.user_id
     AND t.ts <= b.ts
     AND t.ts >= b.ts - INTERVAL 7 DAY
     AND t.channel = 'direct'
),
attributed AS (
    SELECT
        b.conversion_id,
        b.revenue,
        COALESCE(nd.channel, dz.channel, 'unattributed') AS channel
    FROM base b
    LEFT JOIN non_direct nd ON nd.conversion_id = b.conversion_id
    LEFT JOIN direct_only dz ON dz.conversion_id = b.conversion_id
)
SELECT
    channel,
    SUM(revenue) AS revenue,
    COUNT(*) AS conversions
FROM attributed
GROUP BY channel
ORDER BY channel;
```

CONFIDENCE: 80
