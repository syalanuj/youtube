```sql
WITH paid_orders AS (
    SELECT order_id, customer_id
    FROM orders
    WHERE status = 'paid'
),
order_revenue AS (
    SELECT i.order_id, SUM(i.qty * i.unit_price) AS revenue
    FROM order_items i
    JOIN paid_orders p ON p.order_id = i.order_id
    GROUP BY i.order_id
),
order_shipments AS (
    SELECT s.order_id, COUNT(*) AS shipments
    FROM shipments s
    JOIN paid_orders p ON p.order_id = s.order_id
    GROUP BY s.order_id
)
SELECT
    p.customer_id,
    SUM(COALESCE(r.revenue, 0)) AS revenue,
    SUM(COALESCE(s.shipments, 0)) AS shipments
FROM paid_orders p
LEFT JOIN order_revenue r ON r.order_id = p.order_id
LEFT JOIN order_shipments s ON s.order_id = p.order_id
GROUP BY p.customer_id
ORDER BY p.customer_id;
```

CONFIDENCE: 85
