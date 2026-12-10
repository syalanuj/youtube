```sql
WITH cohort AS (
    SELECT user_id,
           CAST(date_trunc('month', MIN(signup_ts)) AS DATE) AS cohort_month
    FROM users
    WHERE signup_ts IS NOT NULL
    GROUP BY user_id
),
retained AS (
    SELECT DISTINCT c.user_id
    FROM cohort c
    JOIN activity a
      ON a.user_id = c.user_id
     AND a.active_date >= c.cohort_month + INTERVAL 1 MONTH
     AND a.active_date <  c.cohort_month + INTERVAL 2 MONTH
)
SELECT c.cohort_month,
       COUNT(*) AS users,
       ROUND(COUNT(r.user_id) * 1.0 / COUNT(*), 4) AS retained_share
FROM cohort c
LEFT JOIN retained r ON r.user_id = c.user_id
GROUP BY c.cohort_month
ORDER BY c.cohort_month;
```
CONFIDENCE: 83
