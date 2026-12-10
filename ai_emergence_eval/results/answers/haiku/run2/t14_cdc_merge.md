```sql
WITH last_ev AS (
  SELECT id, name, price, op,
         ROW_NUMBER() OVER (PARTITION BY id ORDER BY seq DESC) AS rn
  FROM staging
),
last_per_key AS (
  SELECT id, name, price, op
  FROM last_ev
  WHERE rn = 1
),
untouched AS (
  SELECT t.id, t.name, t.price
  FROM target t
  WHERE NOT EXISTS (SELECT 1 FROM staging s WHERE s.id = t.id)
),
applied AS (
  SELECT id, name, price
  FROM last_per_key
  WHERE op IN ('I', 'U')
)
SELECT id, name, price FROM untouched
UNION ALL
SELECT id, name, price FROM applied;
```
CONFIDENCE: 80
