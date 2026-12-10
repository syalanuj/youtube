```sql
WITH ordered AS (
    SELECT sensor_id, ts, lower(trim(status)) AS status,
           ROW_NUMBER() OVER (PARTITION BY sensor_id ORDER BY ts) AS rn_all,
           ROW_NUMBER() OVER (PARTITION BY sensor_id, lower(trim(status)) ORDER BY ts) AS rn_status
    FROM sensor_status
)
SELECT sensor_id,
       MIN(ts) AS down_start,
       MAX(ts) AS down_end,
       COUNT(*) AS readings
FROM ordered
WHERE status = 'down'
GROUP BY sensor_id, rn_all - rn_status
ORDER BY sensor_id, down_start;
```
CONFIDENCE: 87
