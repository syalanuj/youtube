```sql
WITH c AS (
  SELECT user_id, CAST(date_trunc('month', signup_ts) AS DATE) AS cohort_month
  FROM users
),
r AS (
  SELECT DISTINCT c.user_id
  FROM c
  JOIN activity a
    ON a.user_id = c.user_id
   AND CAST(date_trunc('month', a.active_date) AS DATE) = CAST(c.cohort_month + INTERVAL 1 MONTH AS DATE)
)
SELECT c.cohort_month,
       count(*) AS users,
       round(count(r.user_id) * 1.0 / count(*), 4) AS retained_share
FROM c
LEFT JOIN r ON r.user_id = c.user_id
GROUP BY c.cohort_month
ORDER BY c.cohort_month;
```
CONFIDENCE: 85
