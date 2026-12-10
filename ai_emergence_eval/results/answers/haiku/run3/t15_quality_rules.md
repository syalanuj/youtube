```sql
WITH dup_ids AS (
    SELECT order_id
    FROM orders
    GROUP BY order_id
    HAVING COUNT(*) > 1
)
SELECT DISTINCT order_id, rule
FROM (
    SELECT d.order_id, 'duplicate_id' AS rule
    FROM dup_ids AS d

    UNION ALL

    SELECT o.order_id, 'orphan_customer' AS rule
    FROM orders AS o
    WHERE o.customer_id IS NULL
       OR NOT EXISTS (
            SELECT 1
            FROM customers AS c
            WHERE c.customer_id = o.customer_id
       )

    UNION ALL

    SELECT o.order_id, 'ship_before_order' AS rule
    FROM orders AS o
    WHERE o.ship_date < o.order_date

    UNION ALL

    SELECT o.order_id, 'non_positive_amount' AS rule
    FROM orders AS o
    WHERE o.amount <= 0

    UNION ALL

    SELECT o.order_id, 'bad_country' AS rule
    FROM orders AS o
    WHERE o.country IS NULL
       OR o.country NOT IN ('SG', 'ES', 'IN')
) AS violations
ORDER BY order_id, rule;
```

CONFIDENCE: 70
