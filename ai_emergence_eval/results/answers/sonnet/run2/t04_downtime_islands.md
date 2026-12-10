```sql
WITH r AS (
  SELECT sensor_id, ts, status,
         row_number() OVER (PARTITION BY sensor_id ORDER BY ts) AS rn
  FROM sensor_status
),
d AS (
  SELECT sensor_id, ts,
         rn - row_number() OVER (PARTITION BY sensor_id ORDER BY ts) AS grp
  FROM r
  WHERE status = 'down'
)
SELECT sensor_id,
       min(ts) AS down_start,
       max(ts) AS down_end,
       count(*) AS readings
FROM d
GROUP BY sensor_id, grp
ORDER BY sensor_id, down_start;
```
CONFIDENCE: 85
