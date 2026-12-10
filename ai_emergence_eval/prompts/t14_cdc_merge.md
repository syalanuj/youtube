You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Table `target(id, name, price)` is the current state. Table `staging(id, name, price, op, seq)` is a batch of change events: `op` is 'I' (insert), 'U' (update) or 'D' (delete), and `seq` is a global ordering. A key can appear several times in the batch. An update for a key that does not exist yet must be treated as an insert.

Write a SELECT that returns what `target` should contain after applying the whole batch. Only the last event per key matters.
Output columns: `id`, `name`, `price`.
