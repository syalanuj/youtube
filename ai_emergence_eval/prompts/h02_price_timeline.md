You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Table `price_rules(rule_id INTEGER, sku VARCHAR, valid_from DATE, valid_to DATE, priority INTEGER, price DECIMAL(10,2))`. Both dates are inclusive. Rules for the same sku can overlap.

On any given day, the effective price of a sku comes from the rule with the highest `priority` that covers that day; if several rules tie on priority, the one with the highest `rule_id` wins. Days covered by no rule have no price.

Return the effective price timeline as non-overlapping periods: consecutive days with the same effective price must be merged into one period, even if the price came from different rules. A day with no rule breaks a period.
Output columns: `sku`, `period_start`, `period_end` (inclusive), `price`. Order by sku, period_start.
