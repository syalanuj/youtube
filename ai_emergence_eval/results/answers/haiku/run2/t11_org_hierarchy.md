```sql
WITH RECURSIVE tree AS (
  SELECT id, 0 AS depth, id AS top_id
  FROM employees
  WHERE manager_id IS NULL
  UNION ALL
  SELECT e.id, t.depth + 1, t.top_id
  FROM employees e
  JOIN tree t ON e.manager_id = t.id
),
anc AS (
  SELECT id AS emp_id, manager_id AS anc_id
  FROM employees
  WHERE manager_id IS NOT NULL
  UNION ALL
  SELECT a.emp_id, e.manager_id
  FROM anc a
  JOIN employees e ON e.id = a.anc_id
  WHERE e.manager_id IS NOT NULL
),
counts AS (
  SELECT anc_id, COUNT(*) AS n
  FROM anc
  GROUP BY anc_id
)
SELECT t.id,
       t.depth,
       t.top_id,
       COALESCE(c.n, 0) AS reports_total
FROM tree t
LEFT JOIN counts c ON c.anc_id = t.id
ORDER BY t.id;
```
CONFIDENCE: 80
