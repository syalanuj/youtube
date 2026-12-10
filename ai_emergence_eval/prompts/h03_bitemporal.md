You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Table `address_history(customer_id, city, valid_from DATE, valid_to DATE, recorded_from TIMESTAMP, recorded_to TIMESTAMP)` is bitemporal: `valid_from`/`valid_to` say when the address was true in the real world, and `recorded_from`/`recorded_to` say when the database held that belief. All intervals are half-open: the start is included and the end is excluded. Corrections close a row's recorded interval and add new rows; nothing is deleted.

Table `questions(q_id, customer_id, as_of_valid DATE, as_of_recorded TIMESTAMP)` asks: "As the database stood at `as_of_recorded`, which city did we believe the customer lived in on `as_of_valid`?"

Answer every question. If the database held no belief for that point, return NULL for the city (keep the question in the output).
Output columns: `q_id`, `city`.
