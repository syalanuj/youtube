```sql
WITH RECURSIVE
tree AS (
    SELECT id AS top_id, id, 0 AS depth
    FROM employees
    WHERE manager_id IS NULL
    UNION ALL
    SELECT t.top_id, e.id, t.depth + 1
    FROM tree t
    JOIN employees e ON e.manager_id = t.id
),
descendants AS (
    SELECT id AS anc_id, id AS desc_id
    FROM employees
    UNION ALL
    SELECT d.anc_id, e.id
    FROM descendants d
    JOIN employees e ON e.manager_id = d.desc_id
),
report_counts AS (
    SELECT anc_id AS id, COUNT(*) - 1 AS reports_total
    FROM descendants
    GROUP BY anc_id
)
SELECT
    t.id,
    t.depth,
    t.top_id,
    COALESCE(rc.reports_total, 0) AS reports_total
FROM tree t
LEFT JOIN report_counts rc ON rc.id = t.id
ORDER BY t.top_id, t.depth, t.id;
```

CONFIDENCE: 80
