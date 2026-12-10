You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
Table `transactions(txn_id INTEGER, account_id VARCHAR, ts TIMESTAMP, kind VARCHAR, amount DECIMAL(10,2))`. `kind` is 'credit' or 'debit'; `amount` is always positive.

For each transaction, return the account balance right after that transaction. Balances start at 0. Process transactions per account in `ts` order; when two transactions share a timestamp, process the lower `txn_id` first. Each row's balance must reflect only the transactions processed up to and including it.
Output columns: `txn_id`, `account_id`, `balance`. Order by account_id, then processing order.
