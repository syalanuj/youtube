```sql
WITH ordered AS (
    SELECT sensor_id,
           ts,
           status,
           ROW_NUMBER() OVER (PARTITION BY sensor_id ORDER BY ts) AS rn_all,
           ROW_NUMBER() OVER (PARTITION BY sensor_id, status ORDER BY ts) AS rn_status
    FROM sensor_status
),
grouped AS (
    SELECT sensor_id, ts, rn_all - rn_status AS grp
    FROM ordered
    WHERE status = 'down'
)
SELECT sensor_id,
       MIN(ts) AS down_start,
       MAX(ts) AS down_end,
       COUNT(*) AS readings
FROM grouped
GROUP BY sensor_id, grp
ORDER BY sensor_id, down_start;
```
CONFIDENCE: 85
