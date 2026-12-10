KIND = "sql"
TITLE = "Build SCD type 2 history from daily snapshots"
CATEGORY = "modelling"
ORDERED = False

SETUP_SQL = """
CREATE TABLE snapshots (snapshot_date DATE, customer_id INTEGER, tier VARCHAR);
INSERT INTO snapshots VALUES
 ('2026-01-01',1,'silver'),('2026-01-02',1,'silver'),('2026-01-03',1,'gold'),('2026-01-04',1,'gold'),
 ('2026-01-05',1,'silver'),('2026-01-06',1,'silver'),
 ('2026-01-01',2,'bronze'),('2026-01-02',2,'bronze'),('2026-01-03',2,'bronze'),('2026-01-04',2,'bronze'),
 ('2026-01-05',2,'bronze'),('2026-01-06',2,'bronze'),
 ('2026-01-03',3,'gold'),('2026-01-04',3,'silver'),('2026-01-05',3,'silver'),('2026-01-06',3,'silver');
"""

PROMPT = """Table `snapshots(snapshot_date DATE, customer_id INTEGER, tier VARCHAR)` holds a full daily snapshot of each customer's tier. Customers can move to a tier and later back to an earlier one.

Build a slowly changing dimension (type 2) table: one row per continuous period in which a customer stayed in the same tier.
Output columns: `customer_id`, `tier`, `valid_from` (first snapshot date of the period), `valid_to` (the first snapshot date of the next period for that customer, or NULL if it is the current period)."""

REFERENCE_SQL = """
WITH c AS (
  SELECT *, CASE WHEN tier IS DISTINCT FROM lag(tier) OVER (PARTITION BY customer_id ORDER BY snapshot_date) THEN 1 ELSE 0 END AS chg
  FROM snapshots),
g AS (SELECT *, SUM(chg) OVER (PARTITION BY customer_id ORDER BY snapshot_date ROWS UNBOUNDED PRECEDING) AS grp FROM c),
p AS (SELECT customer_id, tier, grp, MIN(snapshot_date) AS valid_from FROM g GROUP BY ALL)
SELECT customer_id, tier, valid_from, lead(valid_from) OVER (PARTITION BY customer_id ORDER BY valid_from) AS valid_to FROM p
"""
