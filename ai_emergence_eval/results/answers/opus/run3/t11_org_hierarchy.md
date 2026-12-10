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
    -- (ancestor, descendant) pairs, descendant strictly below ancestor
    SELECT manager_id AS ancestor_id, id AS descendant_id
    FROM employees
    WHERE manager_id IS NOT NULL
    UNION ALL
    SELECT e.manager_id, a.descendant_id
    FROM anc a
    JOIN employees e ON e.id = a.ancestor_id
    WHERE e.manager_id IS NOT NULL
),
counts AS (
    SELECT ancestor_id, COUNT(DISTINCT descendant_id) AS reports_total
    FROM anc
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
CONFIDENCE: 85
