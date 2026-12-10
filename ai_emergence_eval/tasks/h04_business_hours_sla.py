KIND = "sql"
TITLE = "Ticket resolution time in business hours only"
CATEGORY = "hard-temporal"
ORDERED = False

SETUP_SQL = """
CREATE TABLE tickets (ticket_id INTEGER, opened_at TIMESTAMP, resolved_at TIMESTAMP);
CREATE TABLE holidays (day DATE);
INSERT INTO holidays VALUES ('2026-12-08'),('2026-12-25');
INSERT INTO tickets VALUES
 (1,'2026-12-07 10:00','2026-12-07 12:30'),
 (2,'2026-12-07 17:00','2026-12-09 10:00'),
 (3,'2026-12-04 17:30','2026-12-07 09:30'),
 (4,'2026-12-05 11:00','2026-12-05 15:00'),
 (5,'2026-12-07 07:00','2026-12-07 20:00'),
 (6,'2026-12-24 16:00','2026-12-28 09:15'),
 (7,'2026-12-09 18:30','2026-12-10 08:59');
"""

PROMPT = """Tables `tickets(ticket_id, opened_at TIMESTAMP, resolved_at TIMESTAMP)` and `holidays(day DATE)`.

Business hours are Monday to Friday, 09:00 to 18:00, excluding the dates in `holidays`. For each ticket, compute how many business minutes elapsed between opened_at and resolved_at. Time outside business hours does not count, and a ticket opened outside business hours only starts counting at the next business period.
Output columns: `ticket_id`, `business_minutes` (integer)."""

REFERENCE_SQL = """
WITH d AS (
  SELECT t.ticket_id, t.opened_at, t.resolved_at, CAST(x AS DATE) AS day
  FROM tickets t, range(CAST(CAST(t.opened_at AS DATE) AS TIMESTAMP), t.resolved_at + INTERVAL 1 DAY, INTERVAL 1 DAY) r(x)),
w AS (
  SELECT ticket_id, opened_at, resolved_at, day,
    day + INTERVAL 9 HOUR AS ws, day + INTERVAL 18 HOUR AS we
  FROM d WHERE isodow(day) <= 5 AND day NOT IN (SELECT day FROM holidays))
SELECT t.ticket_id, COALESCE(SUM(GREATEST(0, date_diff('minute', GREATEST(w.opened_at, w.ws), LEAST(w.resolved_at, w.we)))), 0) AS business_minutes
FROM tickets t LEFT JOIN w USING (ticket_id) GROUP BY t.ticket_id
"""
