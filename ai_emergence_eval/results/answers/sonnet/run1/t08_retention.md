```sql
WITH u AS (
  SELECT user_id, CAST(date_trunc('month', signup_ts) AS DATE) AS cohort_month
  FROM users
),
ret AS (
  SELECT DISTINCT u.user_id
  FROM u
  JOIN activity a ON a.user_id = u.user_id
  WHERE a.active_date >= u.cohort_month + INTERVAL 1 MONTH
    AND a.active_date <  u.cohort_month + INTERVAL 2 MONTH
)
SELECT u.cohort_month,
       COUNT(*) AS users,
       ROUND(COUNT(r.user_id) * 1.0 / COUNT(*), 4) AS retained_share
FROM u
LEFT JOIN ret r ON r.user_id = u.user_id
GROUP BY u.cohort_month
ORDER BY u.cohort_month
```
CONFIDENCE: 80
