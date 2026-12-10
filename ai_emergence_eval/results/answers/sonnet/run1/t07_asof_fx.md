```sql
SELECT p.payment_id,
       CASE
         WHEN p.currency = 'USD' THEN ROUND(CAST(p.amount AS DOUBLE), 2)
         ELSE ROUND(CAST(p.amount AS DOUBLE) * f.rate_to_usd, 2)
       END AS amount_usd
FROM payments p
ASOF LEFT JOIN fx_rates f
  ON p.currency = f.currency AND p.ts >= f.rate_ts
ORDER BY p.payment_id
```
CONFIDENCE: 82
