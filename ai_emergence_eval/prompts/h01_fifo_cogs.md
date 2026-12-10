You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Table `stock_moves(move_id INTEGER, sku VARCHAR, ts TIMESTAMP, kind VARCHAR, qty INTEGER, unit_cost DECIMAL(10,2))`. `kind` is 'purchase' (with a unit_cost) or 'sale' (unit_cost NULL). `qty` is always positive. Stock never goes negative.

Compute the FIFO cost of goods sold for every sale: each sale consumes units from the oldest purchases first, per sku, and a purchase lot can be split across several sales. Process moves per sku in `ts` order, and by `move_id` when timestamps are equal.
Output columns: `move_id` (the sale), `cogs` (total cost of the units it consumed, rounded to 2 decimals).
