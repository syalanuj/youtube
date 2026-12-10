```sql
WITH ordered AS (
  SELECT sensor_id, ts, status,
         ROW_NUMBER() OVER (PARTITION BY sensor_id ORDER BY ts) AS rn
  FROM sensor_status
),
downs AS (
  SELECT sensor_id, ts,
         rn - ROW_NUMBER() OVER (PARTITION BY sensor_id ORDER BY ts) AS grp
  FROM ordered
  WHERE status = 'down'
)
SELECT sensor_id,
       MIN(ts) AS down_start,
       MAX(ts) AS down_end,
       COUNT(*) AS readings
FROM downs
GROUP BY sensor_id, grp
ORDER BY sensor_id, down_start;
```
CONFIDENCE: 85
