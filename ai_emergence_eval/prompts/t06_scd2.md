You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Table `snapshots(snapshot_date DATE, customer_id INTEGER, tier VARCHAR)` holds a full daily snapshot of each customer's tier. Customers can move to a tier and later back to an earlier one.

Build a slowly changing dimension (type 2) table: one row per continuous period in which a customer stayed in the same tier.
Output columns: `customer_id`, `tier`, `valid_from` (first snapshot date of the period), `valid_to` (the first snapshot date of the next period for that customer, or NULL if it is the current period).
