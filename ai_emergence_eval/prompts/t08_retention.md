You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Tables `users(user_id INTEGER, signup_ts TIMESTAMP)` and `activity(user_id INTEGER, active_date DATE)` (one row per user per active day; it may contain users missing from `users`).

For each signup month (cohort), return the number of users who signed up and the share of them who were active at least once in the calendar month right after their signup month.
Output columns: `cohort_month` (DATE, first day of the month), `users`, `retained_share` (between 0 and 1, rounded to 4 decimals). Order by cohort_month.
