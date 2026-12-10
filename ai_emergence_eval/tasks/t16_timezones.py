KIND = "sql"
TITLE = "Count events per local day across time zones and DST"
CATEGORY = "time"
ORDERED = False

SETUP_SQL = """
CREATE TABLE app_events (user_id INTEGER, ts_utc TIMESTAMP);
CREATE TABLE user_tz (user_id INTEGER, tz VARCHAR);
INSERT INTO user_tz VALUES (1,'Europe/Madrid'),(2,'Asia/Singapore'),(3,'America/New_York');
INSERT INTO app_events VALUES
 (1,'2026-03-28 22:30:00'),(1,'2026-03-28 23:30:00'),(1,'2026-03-29 21:59:00'),(1,'2026-03-29 22:01:00'),
 (2,'2026-03-28 15:59:00'),(2,'2026-03-28 16:00:00'),
 (3,'2026-03-08 04:30:00'),(3,'2026-03-09 03:59:00'),(3,'2026-03-09 04:00:00');
"""

PROMPT = """Tables `app_events(user_id INTEGER, ts_utc TIMESTAMP)` (timestamps are stored in UTC, without a time zone) and `user_tz(user_id INTEGER, tz VARCHAR)` with IANA zone names such as 'Europe/Madrid'.

Count events per user per local calendar date in the user's own time zone. Daylight saving changes must be handled correctly.
Output columns: `user_id`, `local_date` (DATE), `events`."""

REFERENCE_SQL = """
SELECT e.user_id, CAST(timezone(u.tz, CAST(e.ts_utc AS TIMESTAMPTZ)) AS DATE) AS local_date, COUNT(*) AS events
FROM app_events e JOIN user_tz u USING (user_id) GROUP BY ALL
"""
SET_TIMEZONE = "UTC"
