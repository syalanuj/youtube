```sql
WITH p AS (
    SELECT payment_id, ts, amount, upper(trim(currency)) AS currency
    FROM payments
),
r AS (
    SELECT upper(trim(currency)) AS currency, rate_ts, rate_to_usd
    FROM fx_rates
),
matched AS (
    SELECT p.payment_id, p.amount, p.currency, r.rate_to_usd,
           ROW_NUMBER() OVER (PARTITION BY p.payment_id, p.ts, p.currency, p.amount
                              ORDER BY r.rate_ts DESC NULLS LAST) AS rn
    FROM p
    LEFT JOIN r
      ON r.currency = p.currency
     AND r.rate_ts <= p.ts
)
SELECT payment_id,
       ROUND(CASE WHEN currency = 'USD' THEN CAST(amount AS DOUBLE)
                  ELSE CAST(amount AS DOUBLE) * rate_to_usd END, 2) AS amount_usd
FROM matched
WHERE rn = 1
ORDER BY payment_id;
```
CONFIDENCE: 82
