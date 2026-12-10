```sql
WITH v AS (
    SELECT order_id, 'duplicate_id' AS rule
    FROM orders
    WHERE order_id IS NOT NULL
    GROUP BY order_id
    HAVING COUNT(*) > 1

    UNION ALL
    SELECT o.order_id, 'orphan_customer'
    FROM orders o
    WHERE o.customer_id IS NULL
       OR NOT EXISTS (SELECT 1 FROM customers c WHERE c.customer_id = o.customer_id)

    UNION ALL
    SELECT order_id, 'ship_before_order'
    FROM orders
    WHERE ship_date < order_date

    UNION ALL
    SELECT order_id, 'non_positive_amount'
    FROM orders
    WHERE amount <= 0

    UNION ALL
    SELECT order_id, 'bad_country'
    FROM orders
    WHERE country IS NULL OR country NOT IN ('SG', 'ES', 'IN')
)
SELECT DISTINCT order_id, rule
FROM v
ORDER BY order_id, rule;
```
CONFIDENCE: 78
