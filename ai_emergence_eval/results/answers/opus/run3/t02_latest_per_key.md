```sql
SELECT customer_id, email, updated_at
FROM (
    SELECT customer_id, email, updated_at,
           ROW_NUMBER() OVER (
               PARTITION BY customer_id
               ORDER BY updated_at DESC NULLS LAST, ingested_at DESC NULLS LAST
           ) AS rn
    FROM customer_updates
) t
WHERE rn = 1
ORDER BY customer_id;
```
CONFIDENCE: 90
