```sql
SELECT
    p.payment_id,
    ROUND(
        CAST(p.amount AS DOUBLE) *
        CASE
            WHEN p.currency = 'USD' THEN 1.0
            ELSE f.rate_to_usd
        END
    , 2) AS amount_usd
FROM payments p
ASOF LEFT JOIN fx_rates f
    ON p.currency = f.currency
   AND p.ts >= f.rate_ts;
```

CONFIDENCE: 80
