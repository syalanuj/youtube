KIND = "sql"
TITLE = "FIFO cost of goods sold with partial lots and returns"
CATEGORY = "hard-finance"
ORDERED = False

SETUP_SQL = """
CREATE TABLE stock_moves (move_id INTEGER, sku VARCHAR, ts TIMESTAMP, kind VARCHAR, qty INTEGER, unit_cost DECIMAL(10,2));
INSERT INTO stock_moves VALUES
 (1,'A','2026-01-01',  'purchase', 10, 2.00),
 (2,'A','2026-01-02',  'purchase',  5, 3.00),
 (3,'A','2026-01-03',  'sale',      8, NULL),
 (4,'A','2026-01-04',  'sale',      4, NULL),
 (5,'A','2026-01-05',  'purchase', 10, 4.00),
 (6,'A','2026-01-06',  'sale',      6, NULL),
 (7,'B','2026-01-01',  'purchase',  3, 1.00),
 (8,'B','2026-01-02',  'purchase',  3, 1.50),
 (9,'B','2026-01-03',  'sale',      6, NULL),
 (10,'B','2026-01-04', 'purchase',  2, 5.00),
 (11,'B','2026-01-05', 'sale',      1, NULL),
 (12,'A','2026-01-06', 'sale',      1, NULL);
"""

PROMPT = """Table `stock_moves(move_id INTEGER, sku VARCHAR, ts TIMESTAMP, kind VARCHAR, qty INTEGER, unit_cost DECIMAL(10,2))`. `kind` is 'purchase' (with a unit_cost) or 'sale' (unit_cost NULL). `qty` is always positive. Stock never goes negative.

Compute the FIFO cost of goods sold for every sale: each sale consumes units from the oldest purchases first, per sku, and a purchase lot can be split across several sales. Process moves per sku in `ts` order, and by `move_id` when timestamps are equal.
Output columns: `move_id` (the sale), `cogs` (total cost of the units it consumed, rounded to 2 decimals)."""

REFERENCE_SQL = """
WITH p AS (
  SELECT sku, move_id, unit_cost,
    SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id ROWS UNBOUNDED PRECEDING) - qty AS lo,
    SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id ROWS UNBOUNDED PRECEDING) AS hi
  FROM stock_moves WHERE kind = 'purchase'),
s AS (
  SELECT sku, move_id,
    SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id ROWS UNBOUNDED PRECEDING) - qty AS lo,
    SUM(qty) OVER (PARTITION BY sku ORDER BY ts, move_id ROWS UNBOUNDED PRECEDING) AS hi
  FROM stock_moves WHERE kind = 'sale')
SELECT s.move_id, ROUND(SUM(GREATEST(0, LEAST(s.hi, p.hi) - GREATEST(s.lo, p.lo)) * p.unit_cost), 2) AS cogs
FROM s JOIN p USING (sku) GROUP BY s.move_id
"""
