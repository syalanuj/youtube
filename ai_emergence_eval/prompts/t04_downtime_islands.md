You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Table `sensor_status(sensor_id VARCHAR, ts TIMESTAMP, status VARCHAR)` has one reading per sensor per minute, with status 'up' or 'down'. Rows are not stored in time order.

Find every continuous run of consecutive 'down' readings per sensor. A run ends when the next reading for that sensor is 'up' or when there are no more readings.
Output one row per run: `sensor_id`, `down_start` (ts of the first down reading), `down_end` (ts of the last down reading), `readings` (number of down readings in the run).
