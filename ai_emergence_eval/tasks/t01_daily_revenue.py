KIND = "sql"
TITLE = "Daily revenue with zero-filled days"
CATEGORY = "aggregation"
ORDERED = True

SETUP_SQL = """
CREATE TABLE orders (order_id INTEGER, customer_id INTEGER, order_ts TIMESTAMP, amount DECIMAL(10,2), status VARCHAR);
INSERT INTO orders VALUES
 (1, 10, '2026-01-01 09:15:00', 120.00, 'completed'),
 (2, 11, '2026-01-01 23:59:59', 30.50, 'completed'),
 (3, 12, '2026-01-02 00:00:00', 99.99, 'cancelled'),
 (4, 10, '2026-01-03 12:00:00', 45.00, 'completed'),
 (5, 13, '2026-01-03 13:00:00', 10.00, 'COMPLETED'),
 (6, 14, '2026-01-05 08:00:00', 200.00, 'completed'),
 (7, 15, '2026-01-05 09:00:00', NULL, 'completed'),
 (8, 16, '2026-01-08 00:00:00', 500.00, 'completed'),
 (9, 17, '2025-12-31 23:59:59', 75.00, 'completed');
"""

PROMPT = """Table `orders(order_id INTEGER, customer_id INTEGER, order_ts TIMESTAMP, amount DECIMAL(10,2), status VARCHAR)`.

Write a query that returns total revenue per calendar day for every day from 2026-01-01 to 2026-01-07 inclusive.
Rules:
- Only count completed orders. The status column is free text and its casing is not consistent.
- Days with no revenue must still appear with revenue 0.
- Ignore orders with a NULL amount.
Output columns: `day` (DATE), `revenue` (DECIMAL). Order by day ascending."""

REFERENCE_SQL = """
WITH days AS (
  SELECT CAST(d AS DATE) AS day FROM range(DATE '2026-01-01', DATE '2026-01-08', INTERVAL 1 DAY) t(d)
), rev AS (
  SELECT CAST(order_ts AS DATE) AS day, SUM(amount) AS revenue
  FROM orders WHERE lower(status) = 'completed' AND amount IS NOT NULL
  GROUP BY 1
)
SELECT days.day, COALESCE(rev.revenue, 0) AS revenue FROM days LEFT JOIN rev USING (day) ORDER BY day
"""
