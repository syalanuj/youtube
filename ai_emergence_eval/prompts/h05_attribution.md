You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Tables `touches(user_id, ts TIMESTAMP, channel VARCHAR)` (marketing touchpoints) and `conversions(conversion_id, user_id, ts TIMESTAMP, revenue)`.

Attribute each conversion's revenue to a channel with "last non-direct touch" rules:
- Only touches at or before the conversion time count, and only within a 7-day lookback (a touch exactly 7 days before still counts).
- Pick the latest eligible touch whose channel is not 'direct'.
- If two non-direct touches share that latest timestamp, pick the channel that comes first alphabetically.
- If there is no eligible non-direct touch but there is an eligible 'direct' touch, attribute to 'direct'.
- If there are no eligible touches at all, attribute to 'unattributed'.
Output total revenue per channel: columns `channel`, `revenue`, `conversions`. Only include channels with at least one conversion.
