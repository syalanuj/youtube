KIND = "sql"
TITLE = "Resolve overlapping price rules into one effective timeline"
CATEGORY = "hard-intervals"
ORDERED = True

SETUP_SQL = """
CREATE TABLE price_rules (rule_id INTEGER, sku VARCHAR, valid_from DATE, valid_to DATE, priority INTEGER, price DECIMAL(10,2));
INSERT INTO price_rules VALUES
 (1,'X','2026-01-01','2026-01-31',1,10.00),
 (2,'X','2026-01-10','2026-01-15',5, 8.00),
 (3,'X','2026-01-13','2026-01-20',3, 9.00),
 (4,'X','2026-01-20','2026-02-05',5, 8.00),
 (5,'X','2026-02-10','2026-02-12',1,10.00),
 (6,'Y','2026-01-01','2026-01-05',2, 5.00),
 (7,'Y','2026-01-03','2026-01-08',2, 4.50),
 (8,'Y','2026-01-06','2026-01-08',1, 6.00);
"""

PROMPT = """Table `price_rules(rule_id INTEGER, sku VARCHAR, valid_from DATE, valid_to DATE, priority INTEGER, price DECIMAL(10,2))`. Both dates are inclusive. Rules for the same sku can overlap.

On any given day, the effective price of a sku comes from the rule with the highest `priority` that covers that day; if several rules tie on priority, the one with the highest `rule_id` wins. Days covered by no rule have no price.

Return the effective price timeline as non-overlapping periods: consecutive days with the same effective price must be merged into one period, even if the price came from different rules. A day with no rule breaks a period.
Output columns: `sku`, `period_start`, `period_end` (inclusive), `price`. Order by sku, period_start."""

REFERENCE_SQL = """
WITH days AS (
  SELECT r.sku, CAST(d AS DATE) AS day, r.rule_id, r.priority, r.price
  FROM price_rules r, range(r.valid_from, r.valid_to + INTERVAL 1 DAY, INTERVAL 1 DAY) t(d)),
eff AS (
  SELECT sku, day, price FROM (
    SELECT *, row_number() OVER (PARTITION BY sku, day ORDER BY priority DESC, rule_id DESC) rn FROM days) WHERE rn = 1),
g AS (
  SELECT *, CASE WHEN lag(day) OVER w = day - 1 AND lag(price) OVER w = price THEN 0 ELSE 1 END AS brk
  FROM eff WINDOW w AS (PARTITION BY sku ORDER BY day)),
g2 AS (SELECT *, SUM(brk) OVER (PARTITION BY sku ORDER BY day ROWS UNBOUNDED PRECEDING) AS grp FROM g)
SELECT sku, MIN(day) AS period_start, MAX(day) AS period_end, ANY_VALUE(price) AS price
FROM g2 GROUP BY sku, grp ORDER BY sku, period_start
"""
