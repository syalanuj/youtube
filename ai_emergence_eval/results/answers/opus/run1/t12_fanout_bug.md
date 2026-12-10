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
    SELECT order_id, COUNT(shipment_id) AS shipments
    FROM shipments
    GROUP BY order_id
)
SELECT p.customer_id,
       COALESCE(SUM(ir.revenue), 0) AS revenue,
       COALESCE(SUM(sc.shipments), 0) AS shipments
FROM paid p
LEFT JOIN item_rev ir ON ir.order_id = p.order_id
LEFT JOIN ship_cnt sc ON sc.order_id = p.order_id
GROUP BY p.customer_id
ORDER BY p.customer_id;
```
CONFIDENCE: 78
