```sql
WITH RECURSIVE tree(id, top_id, depth) AS (
  SELECT id, id, 0 FROM employees WHERE manager_id IS NULL
  UNION ALL
  SELECT e.id, t.top_id, t.depth + 1
  FROM employees e
  JOIN tree t ON e.manager_id = t.id
),
closure(anc, id) AS (
  SELECT id, id FROM employees
  UNION ALL
  SELECT c.anc, e.id
  FROM closure c
  JOIN employees e ON e.manager_id = c.id
),
cnt AS (
  SELECT anc AS id, count(*) - 1 AS reports_total
  FROM closure
  GROUP BY anc
)
SELECT t.id, t.depth, t.top_id, cnt.reports_total
FROM tree t
JOIN cnt ON cnt.id = t.id
ORDER BY t.id;
```
CONFIDENCE: 88
