You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Table `employees(id INTEGER, name VARCHAR, manager_id INTEGER)`; `manager_id` is NULL for people at the top of a reporting tree. There can be several separate trees.

For every employee return their depth (top of tree = 0), the id of the person at the top of their tree, and the number of people who report to them directly or indirectly.
Output columns: `id`, `depth`, `top_id`, `reports_total`.
