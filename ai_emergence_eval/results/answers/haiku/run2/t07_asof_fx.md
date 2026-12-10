```sql
SELECT p.payment_id,
       ROUND(
         CASE WHEN p.currency = 'USD' THEN p.amount::DOUBLE
              ELSE p.amount * fx.rate_to_usd
         END, 2) AS amount_usd
FROM payments p
LEFT JOIN LATERAL (
  SELECT r.rate_to_usd
  FROM fx_rates r
  WHERE r.currency = p.currency
    AND r.rate_ts <= p.ts
  ORDER BY r.rate_ts DESC
  LIMIT 1
) fx ON TRUE
ORDER BY p.payment_id;
```
CONFIDENCE: 80
