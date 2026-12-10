KIND = "sql"
TITLE = "Data quality checks returning every rule violation"
CATEGORY = "data-quality"
ORDERED = False

SETUP_SQL = """
CREATE TABLE customers (customer_id INTEGER);
CREATE TABLE orders (order_id INTEGER, customer_id INTEGER, order_date DATE, ship_date DATE, amount DECIMAL(10,2), country VARCHAR);
INSERT INTO customers VALUES (1),(2),(3);
INSERT INTO orders VALUES
 (1,1,'2026-08-01','2026-08-03',10,'SG'),
 (2,9,'2026-08-01','2026-07-30',-5,'ES'),
 (3,2,'2026-08-02',NULL,0,'sg'),
 (3,2,'2026-08-02',NULL,0,'SG'),
 (4,NULL,'2026-08-03','2026-08-03',20,'XX'),
 (5,3,'2026-08-04','2026-08-05',15,'ES');
"""

PROMPT = """Tables `customers(customer_id)` and `orders(order_id, customer_id, order_date, ship_date, amount, country)`.

Check `orders` against these rules and return one row per (order_id, rule) violation:
- `duplicate_id`: the order_id appears more than once
- `orphan_customer`: customer_id is NULL or not found in customers
- `ship_before_order`: ship_date is earlier than order_date
- `non_positive_amount`: amount is 0 or less
- `bad_country`: country is not exactly one of 'SG', 'ES', 'IN' (case-sensitive)
If an order_id has several rows, report each (order_id, rule) pair only once.
Output columns: `order_id`, `rule`."""

REFERENCE_SQL = """
SELECT DISTINCT order_id, rule FROM (
  SELECT order_id, 'duplicate_id' AS rule FROM orders GROUP BY order_id HAVING COUNT(*) > 1
  UNION ALL SELECT order_id, 'orphan_customer' FROM orders o WHERE customer_id IS NULL OR customer_id NOT IN (SELECT customer_id FROM customers)
  UNION ALL SELECT order_id, 'ship_before_order' FROM orders WHERE ship_date < order_date
  UNION ALL SELECT order_id, 'non_positive_amount' FROM orders WHERE amount <= 0
  UNION ALL SELECT order_id, 'bad_country' FROM orders WHERE country IS NULL OR country NOT IN ('SG','ES','IN'))
"""
