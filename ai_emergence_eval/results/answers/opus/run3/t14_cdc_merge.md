```sql
WITH last_event AS (
    SELECT id, name, price, op
    FROM (
        SELECT id, name, price, op,
               ROW_NUMBER() OVER (PARTITION BY id ORDER BY seq DESC) AS rn
        FROM staging
    ) s
    WHERE rn = 1
)
SELECT t.id, t.name, t.price
FROM target t
WHERE NOT EXISTS (SELECT 1 FROM last_event l WHERE l.id = t.id)
UNION ALL
SELECT l.id, l.name, l.price
FROM last_event l
WHERE upper(trim(l.op)) IN ('I', 'U')
ORDER BY id;
```
CONFIDENCE: 85
