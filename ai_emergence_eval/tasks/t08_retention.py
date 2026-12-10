KIND = "sql"
TITLE = "Monthly signup cohorts and next-month retention"
CATEGORY = "analytics"
ORDERED = True

SETUP_SQL = """
CREATE TABLE users (user_id INTEGER, signup_ts TIMESTAMP);
CREATE TABLE activity (user_id INTEGER, active_date DATE);
INSERT INTO users VALUES (1,'2026-01-05'),(2,'2026-01-20'),(3,'2026-01-31 23:00'),(4,'2026-02-01'),(5,'2026-02-14'),(6,'2026-03-03');
INSERT INTO activity VALUES
 (1,'2026-01-06'),(1,'2026-02-10'),(1,'2026-02-11'),(2,'2026-03-01'),(3,'2026-02-01'),
 (4,'2026-02-02'),(4,'2026-03-31'),(5,'2026-02-15'),(6,'2026-04-01'),(7,'2026-02-01');
"""

PROMPT = """Tables `users(user_id INTEGER, signup_ts TIMESTAMP)` and `activity(user_id INTEGER, active_date DATE)` (one row per user per active day; it may contain users missing from `users`).

For each signup month (cohort), return the number of users who signed up and the share of them who were active at least once in the calendar month right after their signup month.
Output columns: `cohort_month` (DATE, first day of the month), `users`, `retained_share` (between 0 and 1, rounded to 4 decimals). Order by cohort_month."""

REFERENCE_SQL = """
WITH u AS (SELECT user_id, CAST(date_trunc('month', signup_ts) AS DATE) AS cohort_month FROM users),
r AS (SELECT DISTINCT u.user_id FROM u JOIN activity a ON a.user_id = u.user_id
      AND date_trunc('month', a.active_date) = u.cohort_month + INTERVAL 1 MONTH)
SELECT cohort_month, COUNT(*) AS users, ROUND(COUNT(r.user_id) / COUNT(*), 4) AS retained_share
FROM u LEFT JOIN r USING (user_id) GROUP BY cohort_month ORDER BY cohort_month
"""
