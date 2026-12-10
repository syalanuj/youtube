You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Tables `customers(customer_id)` and `orders(order_id, customer_id, order_date, ship_date, amount, country)`.

Check `orders` against these rules and return one row per (order_id, rule) violation:
- `duplicate_id`: the order_id appears more than once
- `orphan_customer`: customer_id is NULL or not found in customers
- `ship_before_order`: ship_date is earlier than order_date
- `non_positive_amount`: amount is 0 or less
- `bad_country`: country is not exactly one of 'SG', 'ES', 'IN' (case-sensitive)
If an order_id has several rows, report each (order_id, rule) pair only once.
Output columns: `order_id`, `rule`.
