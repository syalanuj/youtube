You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Table `events(user_id INTEGER, ts TIMESTAMP)` is a clickstream. Duplicate rows are possible and each counts as an event.

Split each user's events into sessions. A new session starts when the gap since the user's previous event is more than 30 minutes. A gap of exactly 30 minutes stays in the same session. Number sessions per user from 1 in time order.
Output one row per session: `user_id`, `session_no`, `session_start`, `session_end`, `n_events`.
