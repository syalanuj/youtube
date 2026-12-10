```sql
WITH paid AS (
    SELECT order_id, customer_id
    FROM orders
    WHERE status = 'paid'
),
item_rev AS (
    SELECT order_id, SUM(qty * unit_price) AS revenue
    FROM order_items
    GROUP BY order_id
),
ship_cnt AS (
    SELECT order_id, COUNT(DISTINCT shipment_id) AS shipments
    FROM shipments
    GROUP BY order_id
)
SELECT p.customer_id,
       COALESCE(SUM(r.revenue), 0) AS revenue,
       COALESCE(SUM(s.shipments), 0) AS shipments
FROM paid p
LEFT JOIN item_rev r ON r.order_id = p.order_id
LEFT JOIN ship_cnt s ON s.order_id = p.order_id
GROUP BY p.customer_id
ORDER BY p.customer_id;
```
CONFIDENCE: 82
