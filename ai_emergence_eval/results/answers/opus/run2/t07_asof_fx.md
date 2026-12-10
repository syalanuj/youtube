```sql
SELECT p.payment_id,
       ROUND(
           CASE
               WHEN upper(trim(p.currency)) = 'USD' THEN CAST(p.amount AS DOUBLE)
               ELSE CAST(p.amount AS DOUBLE) * f.rate_to_usd
           END, 2) AS amount_usd
FROM payments p
ASOF LEFT JOIN fx_rates f
    ON p.currency = f.currency
   AND p.ts >= f.rate_ts
ORDER BY p.payment_id;
```
CONFIDENCE: 82
