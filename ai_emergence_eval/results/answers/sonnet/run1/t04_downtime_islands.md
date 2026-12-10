```sql
WITH o AS (
  SELECT sensor_id, ts, status,
         row_number() OVER (PARTITION BY sensor_id ORDER BY ts) AS rn
  FROM sensor_status
),
g AS (
  SELECT sensor_id, ts,
         rn - row_number() OVER (PARTITION BY sensor_id ORDER BY ts) AS grp
  FROM o
  WHERE status = 'down'
)
SELECT sensor_id,
       MIN(ts) AS down_start,
       MAX(ts) AS down_end,
       COUNT(*) AS readings
FROM g
GROUP BY sensor_id, grp
ORDER BY sensor_id, down_start
```
CONFIDENCE: 85
