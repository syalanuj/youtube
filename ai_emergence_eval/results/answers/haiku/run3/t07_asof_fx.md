```sql
WITH candidates AS (
    SELECT
        p.payment_id,
        p.amount,
        p.currency,
        CASE WHEN p.currency = 'USD' THEN 1.0 ELSE r.rate_to_usd END AS rate,
        ROW_NUMBER() OVER (
            PARTITION BY p.payment_id
            ORDER BY r.rate_ts DESC NULLS LAST
        ) AS rn
    FROM payments AS p
    LEFT JOIN fx_rates AS r
        ON r.currency = p.currency
       AND r.rate_ts <= p.ts
)
SELECT
    payment_id,
    ROUND(CAST(amount AS DOUBLE) * rate, 2) AS amount_usd
FROM candidates
WHERE rn = 1;
```

CONFIDENCE: 80
