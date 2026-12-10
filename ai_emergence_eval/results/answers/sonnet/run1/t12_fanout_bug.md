```sql
WITH po AS (
  SELECT order_id, customer_id FROM orders WHERE status = 'paid'
),
rev AS (
  SELECT order_id, SUM(qty * unit_price) AS revenue
  FROM order_items
  GROUP BY order_id
),
shp AS (
  SELECT order_id, COUNT(*) AS shipments
  FROM shipments
  GROUP BY order_id
)
SELECT po.customer_id,
       COALESCE(SUM(rev.revenue), 0) AS revenue,
       COALESCE(SUM(shp.shipments), 0) AS shipments
FROM po
LEFT JOIN rev ON rev.order_id = po.order_id
LEFT JOIN shp ON shp.order_id = po.order_id
GROUP BY po.customer_id
ORDER BY po.customer_id
```
CONFIDENCE: 85
