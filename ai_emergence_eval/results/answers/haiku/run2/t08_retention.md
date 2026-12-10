```sql
WITH cohorts AS (
  SELECT user_id,
         CAST(DATE_TRUNC('month', signup_ts) AS DATE) AS cohort_month
  FROM users
),
retained AS (
  SELECT c.user_id, c.cohort_month
  FROM cohorts c
  WHERE EXISTS (
    SELECT 1
    FROM activity a
    WHERE a.user_id = c.user_id
      AND a.active_date >= CAST(c.cohort_month + INTERVAL 1 MONTH AS DATE)
      AND a.active_date <  CAST(c.cohort_month + INTERVAL 2 MONTH AS DATE)
  )
)
SELECT c.cohort_month,
       COUNT(*) AS users,
       ROUND(COUNT(r.user_id)::DOUBLE / COUNT(*), 4) AS retained_share
FROM cohorts c
LEFT JOIN retained r
       ON r.user_id = c.user_id
      AND r.cohort_month = c.cohort_month
GROUP BY c.cohort_month
ORDER BY c.cohort_month;
```
CONFIDENCE: 70
