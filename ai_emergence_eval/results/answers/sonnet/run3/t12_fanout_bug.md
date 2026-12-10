```sql
WITH item_rev AS (
  SELECT order_id, SUM(qty * unit_price) AS revenue
  FROM order_items
  GROUP BY order_id
),
ship_cnt AS (
  SELECT order_id, COUNT(shipment_id) AS shipments
  FROM shipments
  GROUP BY order_id
)
SELECT o.customer_id,
       COALESCE(SUM(r.revenue), 0) AS revenue,
       COALESCE(SUM(s.shipments), 0) AS shipments
FROM orders o
LEFT JOIN item_rev r ON r.order_id = o.order_id
LEFT JOIN ship_cnt s ON s.order_id = o.order_id
WHERE o.status = 'paid'
GROUP BY o.customer_id
ORDER BY o.customer_id;
```
CONFIDENCE: 88
