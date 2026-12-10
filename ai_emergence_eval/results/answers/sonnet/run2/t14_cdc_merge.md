```sql
WITH last AS (
  SELECT id, name, price, op, seq
  FROM staging
  QUALIFY row_number() OVER (PARTITION BY id ORDER BY seq DESC) = 1
)
SELECT id, name, price FROM last WHERE op <> 'D'
UNION ALL
SELECT t.id, t.name, t.price
FROM target t
WHERE NOT EXISTS (SELECT 1 FROM last l WHERE l.id = t.id);
```
CONFIDENCE: 90
