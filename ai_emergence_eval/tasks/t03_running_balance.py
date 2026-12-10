KIND = "sql"
TITLE = "Running account balance with tied timestamps"
CATEGORY = "window"
ORDERED = True

SETUP_SQL = """
CREATE TABLE transactions (txn_id INTEGER, account_id VARCHAR, ts TIMESTAMP, kind VARCHAR, amount DECIMAL(10,2));
INSERT INTO transactions VALUES
 (1, 'A', '2026-02-01 09:00', 'credit', 100.00),
 (3, 'A', '2026-02-01 10:00', 'debit',   30.00),
 (2, 'A', '2026-02-01 10:00', 'credit',  50.00),
 (4, 'B', '2026-02-01 08:00', 'credit',  20.00),
 (5, 'B', '2026-02-02 08:00', 'debit',   25.00),
 (6, 'A', '2026-02-03 00:00', 'debit',  120.00);
"""

PROMPT = """Table `transactions(txn_id INTEGER, account_id VARCHAR, ts TIMESTAMP, kind VARCHAR, amount DECIMAL(10,2))`. `kind` is 'credit' or 'debit'; `amount` is always positive.

For each transaction, return the account balance right after that transaction. Balances start at 0. Process transactions per account in `ts` order; when two transactions share a timestamp, process the lower `txn_id` first. Each row's balance must reflect only the transactions processed up to and including it.
Output columns: `txn_id`, `account_id`, `balance`. Order by account_id, then processing order."""

REFERENCE_SQL = """
SELECT txn_id, account_id,
  SUM(CASE WHEN kind = 'credit' THEN amount ELSE -amount END)
    OVER (PARTITION BY account_id ORDER BY ts, txn_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS balance
FROM transactions ORDER BY account_id, ts, txn_id
"""
