```sql
WITH ordered AS (
  SELECT sensor_id, ts, status,
         ROW_NUMBER() OVER (PARTITION BY sensor_id ORDER BY ts) AS rn_all
  FROM sensor_status
),
downs AS (
  SELECT sensor_id, ts, rn_all,
         ROW_NUMBER() OVER (PARTITION BY sensor_id ORDER BY ts) AS rn_down
  FROM ordered
  WHERE status = 'down'
),
grouped AS (
  SELECT sensor_id, ts, rn_all - rn_down AS grp
  FROM downs
)
SELECT sensor_id,
       MIN(ts) AS down_start,
       MAX(ts) AS down_end,
       COUNT(*) AS readings
FROM grouped
GROUP BY sensor_id, grp
ORDER BY sensor_id, down_start;
```
CONFIDENCE: 75
