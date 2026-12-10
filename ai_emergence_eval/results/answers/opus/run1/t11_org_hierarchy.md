```sql
WITH RECURSIVE chain(emp_id, anc_id, dist) AS (
    SELECT id, id, 0
    FROM employees
    UNION ALL
    SELECT c.emp_id, e.manager_id, c.dist + 1
    FROM chain c
    JOIN employees e ON e.id = c.anc_id
    WHERE e.manager_id IS NOT NULL
      AND c.dist < 10000
),
tops AS (
    SELECT emp_id,
           MAX(dist) AS depth,
           arg_max(anc_id, dist) AS top_id
    FROM chain
    GROUP BY emp_id
),
reports AS (
    SELECT anc_id, COUNT(DISTINCT emp_id) AS reports_total
    FROM chain
    WHERE dist > 0
    GROUP BY anc_id
)
SELECT e.id,
       t.depth,
       t.top_id,
       COALESCE(r.reports_total, 0) AS reports_total
FROM employees e
JOIN tops t ON t.emp_id = e.id
LEFT JOIN reports r ON r.anc_id = e.id
ORDER BY e.id;
```
CONFIDENCE: 82
