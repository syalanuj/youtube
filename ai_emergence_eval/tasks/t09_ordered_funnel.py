KIND = "sql"
TITLE = "Ordered conversion funnel"
CATEGORY = "analytics"
ORDERED = True

SETUP_SQL = """
CREATE TABLE funnel_events (user_id INTEGER, ts TIMESTAMP, step VARCHAR);
INSERT INTO funnel_events VALUES
 (1,'2026-06-01 10:00','view'),(1,'2026-06-01 10:05','cart'),(1,'2026-06-01 10:10','purchase'),
 (2,'2026-06-01 10:00','cart'),(2,'2026-06-01 10:05','view'),(2,'2026-06-01 10:10','purchase'),
 (3,'2026-06-01 10:00','view'),(3,'2026-06-01 10:01','view'),(3,'2026-06-01 10:02','cart'),
 (4,'2026-06-01 10:00','purchase'),(4,'2026-06-01 11:00','view'),
 (5,'2026-06-01 10:00','view'),(5,'2026-06-01 10:05','purchase'),(5,'2026-06-01 10:06','cart'),
 (6,'2026-06-01 09:00','cart'),(6,'2026-06-01 10:00','view'),(6,'2026-06-01 10:30','cart'),(6,'2026-06-01 10:40','purchase');
"""

PROMPT = """Table `funnel_events(user_id INTEGER, ts TIMESTAMP, step VARCHAR)` with steps 'view', 'cart', 'purchase'.

Build a strict ordered funnel: a user reaches 'view' if they have any view; reaches 'cart' if they have a cart event after one of their views; reaches 'purchase' if they have a purchase after such a cart event. Each user counts at most once per step.
Output columns: `step`, `users`. Rows in funnel order: view, cart, purchase."""

REFERENCE_SQL = """
WITH v AS (SELECT user_id, MIN(ts) AS v_ts FROM funnel_events WHERE step='view' GROUP BY 1),
c AS (SELECT e.user_id, MIN(e.ts) AS c_ts FROM funnel_events e JOIN v USING (user_id) WHERE e.step='cart' AND e.ts > v.v_ts GROUP BY 1),
p AS (SELECT DISTINCT e.user_id FROM funnel_events e JOIN c USING (user_id) WHERE e.step='purchase' AND e.ts > c.c_ts)
SELECT 'view' AS step, (SELECT COUNT(*) FROM v) AS users
UNION ALL SELECT 'cart', (SELECT COUNT(*) FROM c)
UNION ALL SELECT 'purchase', (SELECT COUNT(*) FROM p)
"""
