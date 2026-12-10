You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Table `raw_events(event_id INTEGER, payload VARCHAR)`. `payload` should be JSON like `{"order":{"items":[{"sku":"A","qty":2}, ...]}}`, but the feed is messy: some payloads are not valid JSON, some have no items array, `qty` is sometimes a string, and sometimes missing.

Return one row per item. Skip events whose payload is not valid JSON or has no items. Cast qty to INTEGER; when qty is missing use 1.
Output columns: `event_id`, `sku`, `qty`.
