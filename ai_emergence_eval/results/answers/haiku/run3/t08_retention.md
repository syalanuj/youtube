```sql
WITH cohorts AS (
    SELECT
        user_id,
        CAST(DATE_TRUNC('month', signup_ts) AS DATE) AS cohort_month,
        CAST(DATE_TRUNC('month', signup_ts) + INTERVAL 1 MONTH AS DATE) AS next_month
    FROM users
),
retained AS (
    SELECT DISTINCT
        c.user_id,
        c.cohort_month
    FROM cohorts AS c
    JOIN activity AS a
        ON a.user_id = c.user_id
    WHERE a.active_date >= c.next_month
      AND a.active_date < CAST(c.next_month + INTERVAL 1 MONTH AS DATE)
)
SELECT
    c.cohort_month,
    COUNT(DISTINCT c.user_id) AS users,
    ROUND(
        COUNT(DISTINCT r.user_id) * 1.0 / COUNT(DISTINCT c.user_id),
        4
    ) AS retained_share
FROM cohorts AS c
LEFT JOIN retained AS r
    ON r.user_id = c.user_id
   AND r.cohort_month = c.cohort_month
GROUP BY c.cohort_month
ORDER BY c.cohort_month;
```

CONFIDENCE: 75
