```sql
WITH violations AS (
    SELECT order_id, 'duplicate_id' AS rule
    FROM orders
    GROUP BY order_id
    HAVING COUNT(*) > 1

    UNION

    SELECT o.order_id, 'orphan_customer' AS rule
    FROM orders o
    WHERE o.customer_id IS NULL
       OR NOT EXISTS (SELECT 1 FROM customers c WHERE c.customer_id = o.customer_id)

    UNION

    SELECT order_id, 'ship_before_order' AS rule
    FROM orders
    WHERE ship_date < order_date

    UNION

    SELECT order_id, 'non_positive_amount' AS rule
    FROM orders
    WHERE amount <= 0

    UNION

    SELECT order_id, 'bad_country' AS rule
    FROM orders
    WHERE country IS NULL OR country NOT IN ('SG', 'ES', 'IN')
)
SELECT DISTINCT order_id, rule
FROM violations
ORDER BY order_id, rule;
```
CONFIDENCE: 75
