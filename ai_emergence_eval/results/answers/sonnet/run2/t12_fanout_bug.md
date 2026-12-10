```sql
WITH paid AS (
  SELECT order_id, customer_id FROM orders WHERE status = 'paid'
),
rev AS (
  SELECT order_id, SUM(qty * unit_price) AS r FROM order_items GROUP BY order_id
),
sh AS (
  SELECT order_id, COUNT(shipment_id) AS n FROM shipments GROUP BY order_id
)
SELECT p.customer_id,
       COALESCE(SUM(rev.r), 0) AS revenue,
       CAST(COALESCE(SUM(sh.n), 0) AS BIGINT) AS shipments
FROM paid p
LEFT JOIN rev ON rev.order_id = p.order_id
LEFT JOIN sh ON sh.order_id = p.order_id
GROUP BY p.customer_id
ORDER BY p.customer_id;
```
CONFIDENCE: 85
