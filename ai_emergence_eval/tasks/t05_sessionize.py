KIND = "sql"
TITLE = "Sessionize clickstream with a 30-minute timeout"
CATEGORY = "window"
ORDERED = False

SETUP_SQL = """
CREATE TABLE events (user_id INTEGER, ts TIMESTAMP);
INSERT INTO events VALUES
 (1,'2026-04-01 10:00'),(1,'2026-04-01 10:10'),(1,'2026-04-01 10:40'),(1,'2026-04-01 11:10:01'),
 (1,'2026-04-01 11:20'),(2,'2026-04-01 09:00'),(2,'2026-04-01 09:00'),(2,'2026-04-01 12:00'),
 (3,'2026-04-01 23:50'),(3,'2026-04-02 00:10');
"""

PROMPT = """Table `events(user_id INTEGER, ts TIMESTAMP)` is a clickstream. Duplicate rows are possible and each counts as an event.

Split each user's events into sessions. A new session starts when the gap since the user's previous event is more than 30 minutes. A gap of exactly 30 minutes stays in the same session. Number sessions per user from 1 in time order.
Output one row per session: `user_id`, `session_no`, `session_start`, `session_end`, `n_events`."""

REFERENCE_SQL = """
WITH g AS (
  SELECT user_id, ts,
    CASE WHEN lag(ts) OVER (PARTITION BY user_id ORDER BY ts) IS NULL
          OR ts - lag(ts) OVER (PARTITION BY user_id ORDER BY ts) > INTERVAL 30 MINUTE THEN 1 ELSE 0 END AS new_s
  FROM events),
s AS (SELECT *, SUM(new_s) OVER (PARTITION BY user_id ORDER BY ts ROWS UNBOUNDED PRECEDING) AS session_no FROM g)
SELECT user_id, session_no, MIN(ts) AS session_start, MAX(ts) AS session_end, COUNT(*) AS n_events
FROM s GROUP BY user_id, session_no
"""
