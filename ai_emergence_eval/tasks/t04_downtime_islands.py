KIND = "sql"
TITLE = "Gaps and islands: sensor downtime windows"
CATEGORY = "gaps-islands"
ORDERED = False

SETUP_SQL = """
CREATE TABLE sensor_status (sensor_id VARCHAR, ts TIMESTAMP, status VARCHAR);
INSERT INTO sensor_status VALUES
 ('s1','2026-03-01 00:00','up'),('s1','2026-03-01 00:01','down'),('s1','2026-03-01 00:02','down'),
 ('s1','2026-03-01 00:03','up'),('s1','2026-03-01 00:04','down'),('s1','2026-03-01 00:05','up'),
 ('s2','2026-03-01 00:00','down'),('s2','2026-03-01 00:01','down'),('s2','2026-03-01 00:02','down'),
 ('s2','2026-03-01 00:03','up'),
 ('s3','2026-03-01 00:00','up'),('s3','2026-03-01 00:01','up'),
 ('s4','2026-03-01 00:03','down'),('s4','2026-03-01 00:00','down'),('s4','2026-03-01 00:01','up'),('s4','2026-03-01 00:02','down');
"""

PROMPT = """Table `sensor_status(sensor_id VARCHAR, ts TIMESTAMP, status VARCHAR)` has one reading per sensor per minute, with status 'up' or 'down'. Rows are not stored in time order.

Find every continuous run of consecutive 'down' readings per sensor. A run ends when the next reading for that sensor is 'up' or when there are no more readings.
Output one row per run: `sensor_id`, `down_start` (ts of the first down reading), `down_end` (ts of the last down reading), `readings` (number of down readings in the run)."""

REFERENCE_SQL = """
WITH x AS (
  SELECT *, row_number() OVER (PARTITION BY sensor_id ORDER BY ts)
          - row_number() OVER (PARTITION BY sensor_id, status ORDER BY ts) AS grp
  FROM sensor_status)
SELECT sensor_id, MIN(ts) AS down_start, MAX(ts) AS down_end, COUNT(*) AS readings
FROM x WHERE status = 'down' GROUP BY sensor_id, grp
"""
