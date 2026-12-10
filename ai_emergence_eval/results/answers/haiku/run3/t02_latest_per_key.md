```sql
WITH ranked AS (
    SELECT
        customer_id,
        email,
        updated_at,
        ROW_NUMBER() OVER (
            PARTITION BY customer_id
            ORDER BY updated_at DESC NULLS LAST, ingested_at DESC NULLS LAST
        ) AS rn
    FROM customer_updates
)
SELECT
    customer_id,
    email,
    updated_at
FROM ranked
WHERE rn = 1;
```

CONFIDENCE: 85
