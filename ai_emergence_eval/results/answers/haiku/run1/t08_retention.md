```sql
WITH cohorts AS (
    SELECT
        user_id,
        CAST(date_trunc('month', signup_ts) AS DATE) AS cohort_month
    FROM users
),
retained AS (
    SELECT DISTINCT
        c.user_id,
        c.cohort_month
    FROM cohorts c
    JOIN activity a
      ON a.user_id = c.user_id
     AND CAST(date_trunc('month', a.active_date) AS DATE) = CAST(c.cohort_month + INTERVAL 1 MONTH AS DATE)
),
cohort_sizes AS (
    SELECT cohort_month, COUNT(*) AS users
    FROM cohorts
    GROUP BY cohort_month
),
retained_counts AS (
    SELECT cohort_month, COUNT(*) AS retained_users
    FROM retained
    GROUP BY cohort_month
)
SELECT
    s.cohort_month,
    s.users,
    ROUND(COALESCE(r.retained_users, 0) * 1.0 / s.users, 4) AS retained_share
FROM cohort_sizes s
LEFT JOIN retained_counts r USING (cohort_month)
ORDER BY s.cohort_month;
```

CONFIDENCE: 80
