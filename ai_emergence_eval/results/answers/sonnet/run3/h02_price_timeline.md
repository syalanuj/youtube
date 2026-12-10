```sql
WITH days AS (
  SELECT r.sku, CAST(d.day AS DATE) AS day, r.priority, r.rule_id, r.price
  FROM price_rules r,
       UNNEST(generate_series(CAST(r.valid_from AS TIMESTAMP), CAST(r.valid_to AS TIMESTAMP), INTERVAL 1 DAY)) AS d(day)
),
eff AS (
  SELECT sku, day, price
  FROM days
  QUALIFY ROW_NUMBER() OVER (PARTITION BY sku, day ORDER BY priority DESC, rule_id DESC) = 1
),
grp AS (
  SELECT sku, day, price,
         day - CAST(ROW_NUMBER() OVER (PARTITION BY sku, price ORDER BY day) AS INTEGER) AS g
  FROM eff
)
SELECT sku,
       MIN(day) AS period_start,
       MAX(day) AS period_end,
       price
FROM grp
GROUP BY sku, price, g
ORDER BY sku, period_start
```
CONFIDENCE: 82
