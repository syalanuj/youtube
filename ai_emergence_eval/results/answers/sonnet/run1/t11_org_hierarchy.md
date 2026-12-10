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
  SELECT id AS ancestor, id AS descendant FROM employees
  UNION ALL
  SELECT a.ancestor, e.id
  FROM anc a
  JOIN employees e ON e.manager_id = a.descendant
),
cnt AS (
  SELECT ancestor AS id, COUNT(*) - 1 AS reports_total
  FROM anc
  GROUP BY ancestor
)
SELECT t.id, t.depth, t.top_id, COALESCE(c.reports_total, 0) AS reports_total
FROM tree t
LEFT JOIN cnt c ON c.id = t.id
ORDER BY t.id
```
CONFIDENCE: 85
