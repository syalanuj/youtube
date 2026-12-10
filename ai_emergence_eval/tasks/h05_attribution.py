KIND = "sql"
TITLE = "Last non-direct touch attribution with a lookback window"
CATEGORY = "hard-analytics"
ORDERED = False

SETUP_SQL = """
CREATE TABLE touches (user_id INTEGER, ts TIMESTAMP, channel VARCHAR);
CREATE TABLE conversions (conversion_id INTEGER, user_id INTEGER, ts TIMESTAMP, revenue DECIMAL(10,2));
INSERT INTO touches VALUES
 (1,'2026-05-01 10:00','search'),(1,'2026-05-03 10:00','direct'),(1,'2026-05-05 10:00','email'),
 (1,'2026-05-05 12:00','direct'),
 (2,'2026-04-20 10:00','social'),(2,'2026-05-02 09:00','direct'),
 (3,'2026-05-01 00:00','display'),(3,'2026-05-08 00:00','search'),(3,'2026-05-08 00:00','email'),
 (4,'2026-05-01 10:00','direct'),
 (5,'2026-05-10 10:00','search'),
 (6,'2026-05-01 12:00','social');
INSERT INTO conversions VALUES
 (100,1,'2026-05-05 13:00',50),(101,1,'2026-05-20 10:00',30),(102,2,'2026-05-02 10:00',40),
 (103,3,'2026-05-08 00:00',70),(104,4,'2026-05-01 11:00',20),(105,5,'2026-05-10 09:00',10),
 (106,6,'2026-05-08 12:00',15);
"""

PROMPT = """Tables `touches(user_id, ts TIMESTAMP, channel VARCHAR)` (marketing touchpoints) and `conversions(conversion_id, user_id, ts TIMESTAMP, revenue)`.

Attribute each conversion's revenue to a channel with "last non-direct touch" rules:
- Only touches at or before the conversion time count, and only within a 7-day lookback (a touch exactly 7 days before still counts).
- Pick the latest eligible touch whose channel is not 'direct'.
- If two non-direct touches share that latest timestamp, pick the channel that comes first alphabetically.
- If there is no eligible non-direct touch but there is an eligible 'direct' touch, attribute to 'direct'.
- If there are no eligible touches at all, attribute to 'unattributed'.
Output total revenue per channel: columns `channel`, `revenue`, `conversions`. Only include channels with at least one conversion."""

REFERENCE_SQL = """
WITH elig AS (
  SELECT c.conversion_id, c.revenue, t.channel, t.ts
  FROM conversions c JOIN touches t ON t.user_id = c.user_id AND t.ts <= c.ts AND t.ts >= c.ts - INTERVAL 7 DAY),
pick AS (
  SELECT c.conversion_id, c.revenue,
    COALESCE(
      (SELECT e.channel FROM elig e WHERE e.conversion_id = c.conversion_id AND e.channel <> 'direct' ORDER BY e.ts DESC, e.channel ASC LIMIT 1),
      (SELECT 'direct' FROM elig e WHERE e.conversion_id = c.conversion_id LIMIT 1),
      'unattributed') AS channel
  FROM conversions c)
SELECT channel, SUM(revenue) AS revenue, COUNT(*) AS conversions FROM pick GROUP BY channel
"""
