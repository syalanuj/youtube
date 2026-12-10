```sql
WITH RECURSIVE tree AS (
    SELECT
        id,
        0 AS depth,
        id AS top_id
    FROM employees
    WHERE manager_id IS NULL

    UNION ALL

    SELECT
        e.id,
        t.depth + 1 AS depth,
        t.top_id
    FROM employees AS e
    JOIN tree AS t
        ON e.manager_id = t.id
),
pairs AS (
    SELECT
        id AS anc_id,
        id AS desc_id
    FROM employees

    UNION ALL

    SELECT
        p.anc_id,
        e.id AS desc_id
    FROM pairs AS p
    JOIN employees AS e
        ON e.manager_id = p.desc_id
),
reports AS (
    SELECT
        anc_id AS id,
        COUNT(*) - 1 AS reports_total
    FROM pairs
    GROUP BY anc_id
)
SELECT
    t.id,
    t.depth,
    t.top_id,
    r.reports_total
FROM tree AS t
JOIN reports AS r
    ON r.id = t.id
ORDER BY t.id;
```

CONFIDENCE: 75
