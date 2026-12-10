```sql
WITH RECURSIVE tree AS (
    SELECT id,
           0 AS depth,
           id AS top_id,
           [id] AS path
    FROM employees
    WHERE manager_id IS NULL
    UNION ALL
    SELECT e.id,
           t.depth + 1 AS depth,
           t.top_id,
           list_append(t.path, e.id) AS path
    FROM employees e
    JOIN tree t ON e.manager_id = t.id
    WHERE NOT list_contains(t.path, e.id)
),
closure AS (
    SELECT UNNEST(path) AS ancestor_id, id AS descendant_id
    FROM tree
),
counts AS (
    SELECT ancestor_id, COUNT(*) AS reports_total
    FROM closure
    WHERE ancestor_id <> descendant_id
    GROUP BY ancestor_id
)
SELECT t.id,
       t.depth,
       t.top_id,
       COALESCE(c.reports_total, 0) AS reports_total
FROM tree t
LEFT JOIN counts c ON c.ancestor_id = t.id
ORDER BY t.id;
```
CONFIDENCE: 82
