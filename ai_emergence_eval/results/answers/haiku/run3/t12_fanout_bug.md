The bug is a fan-out: joining `order_items` and `shipments` to the same order multiplies every item row by every shipment row, so `SUM(i.qty * i.unit_price)` is counted once per shipment. The fix is to aggregate each child table to one row per order before joining.

```sql
WITH paid_orders AS (
    SELECT order_id, customer_id
    FROM orders
    WHERE status = 'paid'
),
item_totals AS (
    SELECT order_id, SUM(qty * unit_price) AS order_revenue
    FROM order_items
    GROUP BY order_id
),
shipment_counts AS (
    SELECT order_id, COUNT(*) AS n_shipments
    FROM shipments
    GROUP BY order_id
)
SELECT
    p.customer_id,
    COALESCE(SUM(it.order_revenue), 0) AS revenue,
    COALESCE(SUM(sc.n_shipments), 0) AS shipments
FROM paid_orders AS p
LEFT JOIN item_totals AS it
    ON it.order_id = p.order_id
LEFT JOIN shipment_counts AS sc
    ON sc.order_id = p.order_id
GROUP BY p.customer_id
ORDER BY p.customer_id;
```

CONFIDENCE: 85
