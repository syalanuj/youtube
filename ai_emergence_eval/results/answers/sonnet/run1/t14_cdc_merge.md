```sql
WITH last_evt AS (
  SELECT id, name, price, op
  FROM staging
  QUALIFY row_number() OVER (PARTITION BY id ORDER BY seq DESC) = 1
)
SELECT id, name, price
FROM last_evt
WHERE op <> 'D'
UNION ALL
SELECT t.id, t.name, t.price
FROM target t
WHERE NOT EXISTS (SELECT 1 FROM staging s WHERE s.id = t.id)
```
CONFIDENCE: 88
