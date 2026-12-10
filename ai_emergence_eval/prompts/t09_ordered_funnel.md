You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Table `funnel_events(user_id INTEGER, ts TIMESTAMP, step VARCHAR)` with steps 'view', 'cart', 'purchase'.

Build a strict ordered funnel: a user reaches 'view' if they have any view; reaches 'cart' if they have a cart event after one of their views; reaches 'purchase' if they have a purchase after such a cart event. Each user counts at most once per step.
Output columns: `step`, `users`. Rows in funnel order: view, cart, purchase.
