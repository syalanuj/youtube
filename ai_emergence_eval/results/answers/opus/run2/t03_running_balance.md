```sql
SELECT txn_id,
       account_id,
       SUM(CASE WHEN lower(trim(kind)) = 'debit' THEN -amount ELSE amount END) OVER (
           PARTITION BY account_id
           ORDER BY ts, txn_id
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS balance
FROM transactions
ORDER BY account_id, ts, txn_id;
```
CONFIDENCE: 88
