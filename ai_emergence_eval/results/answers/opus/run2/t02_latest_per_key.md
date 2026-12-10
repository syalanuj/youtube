```sql
SELECT customer_id, email, updated_at
FROM customer_updates
QUALIFY ROW_NUMBER() OVER (
    PARTITION BY customer_id
    ORDER BY updated_at DESC NULLS LAST, ingested_at DESC NULLS LAST
) = 1
ORDER BY customer_id;
```
CONFIDENCE: 88
