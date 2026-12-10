You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Tables `app_events(user_id INTEGER, ts_utc TIMESTAMP)` (timestamps are stored in UTC, without a time zone) and `user_tz(user_id INTEGER, tz VARCHAR)` with IANA zone names such as 'Europe/Madrid'.

Count events per user per local calendar date in the user's own time zone. Daylight saving changes must be handled correctly.
Output columns: `user_id`, `local_date` (DATE), `events`.
