You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Table `orders(order_id INTEGER, customer_id INTEGER, order_ts TIMESTAMP, amount DECIMAL(10,2), status VARCHAR)`.

Write a query that returns total revenue per calendar day for every day from 2026-01-01 to 2026-01-07 inclusive.
Rules:
- Only count completed orders. The status column is free text and its casing is not consistent.
- Days with no revenue must still appear with revenue 0.
- Ignore orders with a NULL amount.
Output columns: `day` (DATE), `revenue` (DECIMAL). Order by day ascending.
