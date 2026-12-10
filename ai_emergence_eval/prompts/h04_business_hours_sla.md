You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Tables `tickets(ticket_id, opened_at TIMESTAMP, resolved_at TIMESTAMP)` and `holidays(day DATE)`.

Business hours are Monday to Friday, 09:00 to 18:00, excluding the dates in `holidays`. For each ticket, compute how many business minutes elapsed between opened_at and resolved_at. Time outside business hours does not count, and a ticket opened outside business hours only starts counting at the next business period.
Output columns: `ticket_id`, `business_minutes` (integer).
