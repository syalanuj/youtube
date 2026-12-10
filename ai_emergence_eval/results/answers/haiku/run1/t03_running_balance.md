```sql
SELECT
    txn_id,
    account_id,
    SUM(CASE WHEN kind = 'credit' THEN amount
             WHEN kind = 'debit' THEN -amount
             ELSE 0 END)
        OVER (
            PARTITION BY account_id
            ORDER BY ts ASC, txn_id ASC
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) AS balance
FROM transactions
ORDER BY account_id, ts ASC, txn_id ASC;
```

CONFIDENCE: 85
