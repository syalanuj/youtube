```sql
WITH ordered AS (
    SELECT
        sensor_id,
        ts,
        status,
        SUM(CASE WHEN status = 'up' THEN 1 ELSE 0 END)
            OVER (PARTITION BY sensor_id ORDER BY ts
                  ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS up_seen
    FROM sensor_status
),
down_only AS (
    SELECT sensor_id, ts, up_seen
    FROM ordered
    WHERE status = 'down'
)
SELECT
    sensor_id,
    MIN(ts) AS down_start,
    MAX(ts) AS down_end,
    COUNT(*) AS readings
FROM down_only
GROUP BY sensor_id, up_seen
ORDER BY sensor_id, down_start;
```

CONFIDENCE: 75
