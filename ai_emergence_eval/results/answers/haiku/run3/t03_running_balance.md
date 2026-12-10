```sql
WITH signed AS (
    SELECT
        txn_id,
        account_id,
        ts,
        CASE WHEN kind = 'credit' THEN amount
             WHEN kind = 'debit' THEN -amount
        END AS delta
    FROM transactions
)
SELECT
    txn_id,
    account_id,
    SUM(delta) OVER (
        PARTITION BY account_id
        ORDER BY ts, txn_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS balance
FROM signed
ORDER BY account_id, ts, txn_id;
```

CONFIDENCE: 85
