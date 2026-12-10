You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Tables:
- `payments(payment_id INTEGER, ts TIMESTAMP, amount DECIMAL(12,2), currency VARCHAR)`
- `fx_rates(currency VARCHAR, rate_ts TIMESTAMP, rate_to_usd DOUBLE)`: a new row is published whenever a rate changes. USD has no rows (its rate is always 1).

Convert every payment to USD using the most recent rate published at or before the payment time. If a non-USD payment has no rate published at or before its time, return NULL for its USD amount (keep the payment in the output).
Output columns: `payment_id`, `amount_usd` rounded to 2 decimals.
