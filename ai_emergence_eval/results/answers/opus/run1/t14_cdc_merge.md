```sql
WITH last_evt AS (
    SELECT id, name, price, upper(trim(op)) AS op
    FROM (
        SELECT s.*, ROW_NUMBER() OVER (PARTITION BY id ORDER BY seq DESC) AS rn
        FROM staging s
    ) x
    WHERE rn = 1
)
SELECT t.id, t.name, t.price
FROM target t
WHERE NOT EXISTS (SELECT 1 FROM last_evt l WHERE l.id = t.id)
UNION ALL
SELECT id, name, price
FROM last_evt
WHERE op IN ('I', 'U')
ORDER BY id;
```
CONFIDENCE: 85
