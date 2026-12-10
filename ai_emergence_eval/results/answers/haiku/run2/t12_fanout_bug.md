```sql
WITH paid AS (
  SELECT order_id, customer_id
  FROM orders
  WHERE status = 'paid'
),
order_rev AS (
  SELECT order_id, SUM(qty * unit_price) AS revenue
  FROM order_items
  GROUP BY order_id
),
order_ship AS (
  SELECT order_id, COUNT(*) AS n_ship
  FROM shipments
  GROUP BY order_id
)
SELECT p.customer_id,
       SUM(COALESCE(r.revenue, 0)) AS revenue,
       SUM(COALESCE(s.n_ship, 0)) AS shipments
FROM paid p
LEFT JOIN order_rev r ON r.order_id = p.order_id
LEFT JOIN order_ship s ON s.order_id = p.order_id
GROUP BY p.customer_id;
```
CONFIDENCE: 85
