You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Tables `orders(order_id, customer_id, status)`, `order_items(order_id, sku, qty, unit_price)` and `shipments(shipment_id, order_id, shipped_at)`. An order can be split into several shipments.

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
Output columns: `customer_id`, `revenue`, `shipments`.
