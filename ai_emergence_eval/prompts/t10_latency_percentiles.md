You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Table `requests(endpoint VARCHAR, status_code INTEGER, latency_ms DOUBLE)`.

For each endpoint, compute the median and the 90th percentile latency of successful requests only (status 2xx), using continuous (linearly interpolated) percentiles. Also return the error rate: the share of all the endpoint's requests with status 500 or above. Endpoints with no successful requests must still appear, with NULL percentiles.
Output columns: `endpoint`, `p50_ms`, `p90_ms`, `error_rate`, all numbers rounded to 2 decimals.
