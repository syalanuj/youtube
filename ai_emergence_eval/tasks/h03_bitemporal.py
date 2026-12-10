KIND = "sql"
TITLE = "Bitemporal as-of query: what did we believe, and when"
CATEGORY = "hard-temporal"
ORDERED = False

SETUP_SQL = """
CREATE TABLE address_history (customer_id INTEGER, city VARCHAR, valid_from DATE, valid_to DATE, recorded_from TIMESTAMP, recorded_to TIMESTAMP);
INSERT INTO address_history VALUES
 (1,'Madrid',   '2026-01-01','9999-12-31','2026-01-01 00:00','2026-03-01 10:00'),
 (1,'Madrid',   '2026-01-01','2026-02-15','2026-03-01 10:00','9999-12-31 00:00'),
 (1,'Barcelona','2026-02-15','9999-12-31','2026-03-01 10:00','9999-12-31 00:00'),
 (2,'Singapore','2026-01-01','9999-12-31','2026-01-05 00:00','2026-02-01 00:00'),
 (2,'Pune',     '2026-01-01','9999-12-31','2026-02-01 00:00','9999-12-31 00:00');
CREATE TABLE questions (q_id INTEGER, customer_id INTEGER, as_of_valid DATE, as_of_recorded TIMESTAMP);
INSERT INTO questions VALUES
 (1,1,'2026-02-20','2026-02-25 00:00'),
 (2,1,'2026-02-20','2026-03-02 00:00'),
 (3,1,'2026-02-15','2026-03-01 10:00'),
 (4,1,'2026-02-14','2026-03-05 00:00'),
 (5,2,'2026-01-10','2026-01-04 00:00'),
 (6,2,'2026-01-10','2026-01-20 00:00'),
 (7,2,'2026-01-10','2026-02-01 00:00');
"""

PROMPT = """Table `address_history(customer_id, city, valid_from DATE, valid_to DATE, recorded_from TIMESTAMP, recorded_to TIMESTAMP)` is bitemporal: `valid_from`/`valid_to` say when the address was true in the real world, and `recorded_from`/`recorded_to` say when the database held that belief. All intervals are half-open: the start is included and the end is excluded. Corrections close a row's recorded interval and add new rows; nothing is deleted.

Table `questions(q_id, customer_id, as_of_valid DATE, as_of_recorded TIMESTAMP)` asks: "As the database stood at `as_of_recorded`, which city did we believe the customer lived in on `as_of_valid`?"

Answer every question. If the database held no belief for that point, return NULL for the city (keep the question in the output).
Output columns: `q_id`, `city`."""

REFERENCE_SQL = """
SELECT q.q_id, h.city FROM questions q LEFT JOIN address_history h
  ON h.customer_id = q.customer_id
 AND q.as_of_valid >= h.valid_from AND q.as_of_valid < h.valid_to
 AND q.as_of_recorded >= h.recorded_from AND q.as_of_recorded < h.recorded_to
"""
