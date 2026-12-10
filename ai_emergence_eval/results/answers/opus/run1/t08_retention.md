```sql
WITH u AS (
    SELECT user_id, CAST(date_trunc('month', MIN(signup_ts)) AS DATE) AS cohort_month
    FROM users
    WHERE user_id IS NOT NULL AND signup_ts IS NOT NULL
    GROUP BY user_id
),
ret AS (
    SELECT DISTINCT u.user_id
    FROM u
    JOIN activity a
      ON a.user_id = u.user_id
     AND a.active_date >= CAST(u.cohort_month + INTERVAL 1 MONTH AS DATE)
     AND a.active_date <  CAST(u.cohort_month + INTERVAL 2 MONTH AS DATE)
)
SELECT u.cohort_month,
       COUNT(*) AS users,
       ROUND(COUNT(ret.user_id) * 1.0 / COUNT(*), 4) AS retained_share
FROM u
LEFT JOIN ret ON ret.user_id = u.user_id
GROUP BY u.cohort_month
ORDER BY u.cohort_month;
```
CONFIDENCE: 82
