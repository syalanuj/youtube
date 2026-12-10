```sql
WITH last_evt AS (
  SELECT id, name, price, op
  FROM (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY id ORDER BY seq DESC) AS rn
    FROM staging
  ) s
  WHERE rn = 1
)
SELECT id, name, price
FROM last_evt
WHERE op <> 'D'
UNION ALL
SELECT t.id, t.name, t.price
FROM target t
WHERE NOT EXISTS (SELECT 1 FROM last_evt l WHERE l.id = t.id)
ORDER BY id;
```
CONFIDENCE: 88
