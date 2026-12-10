```sql
SELECT order_id, 'duplicate_id' AS rule
FROM orders
WHERE order_id IS NOT NULL
GROUP BY order_id
HAVING COUNT(*) > 1

UNION

SELECT o.order_id, 'orphan_customer' AS rule
FROM orders o
WHERE o.customer_id IS NULL
   OR NOT EXISTS (SELECT 1 FROM customers c WHERE c.customer_id = o.customer_id)

UNION

SELECT o.order_id, 'ship_before_order' AS rule
FROM orders o
WHERE o.ship_date < o.order_date

UNION

SELECT o.order_id, 'non_positive_amount' AS rule
FROM orders o
WHERE o.amount <= 0

UNION

SELECT o.order_id, 'bad_country' AS rule
FROM orders o
WHERE o.country IS NULL
   OR o.country NOT IN ('SG', 'ES', 'IN');
```

CONFIDENCE: 75
