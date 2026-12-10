```sql
SELECT customer_id, email, updated_at
FROM customer_updates
QUALIFY ROW_NUMBER() OVER (
    PARTITION BY customer_id
    ORDER BY updated_at DESC, ingested_at DESC
) = 1;
```

CONFIDENCE: 85
