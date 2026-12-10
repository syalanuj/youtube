```sql
WITH conv AS (
    SELECT conversion_id, user_id, ts, revenue
    FROM conversions
),
elig AS (
    SELECT
        c.conversion_id,
        t.ts,
        t.channel
    FROM conv c
    JOIN touches t
      ON t.user_id = c.user_id
     AND t.ts <= c.ts
     AND t.ts >= c.ts - INTERVAL 7 DAY
),
nd AS (
    SELECT
        conversion_id,
        channel,
        ROW_NUMBER() OVER (
            PARTITION BY conversion_id
            ORDER BY ts DESC, channel ASC
        ) AS rn
    FROM elig
    WHERE channel <> 'direct'
),
any_direct AS (
    SELECT DISTINCT conversion_id
    FROM elig
),
attr AS (
    SELECT
        c.conversion_id,
        c.revenue,
        COALESCE(
            n.channel,
            CASE WHEN d.conversion_id IS NOT NULL THEN 'direct' END,
            'unattributed'
        ) AS channel
    FROM conv c
    LEFT JOIN (SELECT conversion_id, channel FROM nd WHERE rn = 1) n
      ON n.conversion_id = c.conversion_id
    LEFT JOIN any_direct d
      ON d.conversion_id = c.conversion_id
)
SELECT
    channel,
    SUM(revenue) AS revenue,
    COUNT(*)     AS conversions
FROM attr
GROUP BY channel
ORDER BY channel;
```

CONFIDENCE: 82
