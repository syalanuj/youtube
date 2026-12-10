```sql
WITH ranked AS (
    SELECT
        id,
        name,
        price,
        op,
        ROW_NUMBER() OVER (PARTITION BY id ORDER BY seq DESC) AS rn
    FROM staging
),
last_event AS (
    SELECT id, name, price, op
    FROM ranked
    WHERE rn = 1
),
untouched AS (
    SELECT t.id, t.name, t.price
    FROM target AS t
    WHERE NOT EXISTS (
        SELECT 1
        FROM staging AS s
        WHERE s.id = t.id
    )
)
SELECT id, name, price
FROM untouched
UNION ALL
SELECT id, name, price
FROM last_event
WHERE op <> 'D';
```

CONFIDENCE: 85
