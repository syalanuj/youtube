You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Table `customer_updates(customer_id INTEGER, email VARCHAR, updated_at TIMESTAMP, ingested_at TIMESTAMP)` holds change records from a CDC feed. A customer can appear many times.

Return exactly one row per customer: the record with the latest `updated_at`. If two records share the same latest `updated_at`, keep the one ingested last (latest `ingested_at`). Keep the chosen record as is, even if its email is NULL.
Output columns: `customer_id`, `email`, `updated_at`.
