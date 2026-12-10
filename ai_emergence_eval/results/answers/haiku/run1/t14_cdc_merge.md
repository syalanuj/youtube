```sql
WITH last_event AS (
    SELECT id, name, price, op
    FROM staging
    QUALIFY ROW_NUMBER() OVER (PARTITION BY id ORDER BY seq DESC) = 1
),
surviving_batch AS (
    SELECT id, name, price
    FROM last_event
    WHERE op IN ('I', 'U')
),
untouched_target AS (
    SELECT t.id, t.name, t.price
    FROM target t
    WHERE NOT EXISTS (SELECT 1 FROM staging s WHERE s.id = t.id)
)
SELECT id, name, price FROM untouched_target
UNION ALL
SELECT id, name, price FROM surviving_batch
ORDER BY id;
```

CONFIDENCE: 85
