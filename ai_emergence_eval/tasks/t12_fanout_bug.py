KIND = "sql"
TITLE = "Fix a fan-out join that double counts revenue"
CATEGORY = "debugging"
ORDERED = False

SETUP_SQL = """
CREATE TABLE orders (order_id INTEGER, customer_id INTEGER, status VARCHAR);
CREATE TABLE order_items (order_id INTEGER, sku VARCHAR, qty INTEGER, unit_price DECIMAL(10,2));
CREATE TABLE shipments (shipment_id INTEGER, order_id INTEGER, shipped_at TIMESTAMP);
INSERT INTO orders VALUES (1,100,'paid'),(2,100,'paid'),(3,200,'paid'),(4,300,'refunded'),(5,400,'paid');
INSERT INTO order_items VALUES (1,'x',2,10),(1,'y',1,5),(2,'x',1,10),(3,'z',3,7),(4,'x',1,10),(5,'y',4,5);
INSERT INTO shipments VALUES (11,1,'2026-07-01'),(12,1,'2026-07-02'),(13,2,'2026-07-02'),(14,3,'2026-07-03'),(15,3,'2026-07-04'),(16,3,'2026-07-05');
"""

PROMPT = """Tables `orders(order_id, customer_id, status)`, `order_items(order_id, sku, qty, unit_price)` and `shipments(shipment_id, order_id, shipped_at)`. An order can be split into several shipments.

A colleague wrote this query for "revenue and number of shipments per customer, paid orders only", but finance says the revenue numbers are too high:

```sql
SELECT o.customer_id,
       SUM(i.qty * i.unit_price) AS revenue,
       COUNT(s.shipment_id)      AS shipments
FROM orders o
JOIN order_items i ON i.order_id = o.order_id
JOIN shipments s   ON s.order_id = o.order_id
WHERE o.status = 'paid'
GROUP BY o.customer_id;
```

Write a corrected query. Every paid order's customer must appear, including customers whose orders have not shipped yet (0 shipments).
Output columns: `customer_id`, `revenue`, `shipments`."""

REFERENCE_SQL = """
WITH rev AS (SELECT o.customer_id, SUM(i.qty * i.unit_price) AS revenue FROM orders o JOIN order_items i USING (order_id) WHERE o.status='paid' GROUP BY 1),
shp AS (SELECT o.customer_id, COUNT(s.shipment_id) AS shipments FROM orders o LEFT JOIN shipments s USING (order_id) WHERE o.status='paid' GROUP BY 1)
SELECT customer_id, COALESCE(revenue, 0) AS revenue, shipments FROM shp LEFT JOIN rev USING (customer_id)
"""
