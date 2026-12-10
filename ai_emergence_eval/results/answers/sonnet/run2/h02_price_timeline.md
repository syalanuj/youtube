```sql
WITH days AS (
  SELECT r.rule_id, r.sku, r.priority, r.price,
         CAST(UNNEST(generate_series(CAST(r.valid_from AS TIMESTAMP), CAST(r.valid_to AS TIMESTAMP), INTERVAL 1 DAY)) AS DATE) AS day
  FROM price_rules r
  WHERE r.valid_from <= r.valid_to
),
best AS (
  SELECT sku, day, price
  FROM days
  QUALIFY ROW_NUMBER() OVER (PARTITION BY sku, day ORDER BY priority DESC, rule_id DESC) = 1
),
flagged AS (
  SELECT sku, day, price,
         CASE WHEN LAG(day) OVER w = day - 1 AND LAG(price) OVER w = price THEN 0 ELSE 1 END AS new_grp
  FROM best
  WINDOW w AS (PARTITION BY sku ORDER BY day)
),
grp AS (
  SELECT sku, day, price,
         SUM(new_grp) OVER (PARTITION BY sku ORDER BY day ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS g
  FROM flagged
)
SELECT sku, MIN(day) AS period_start, MAX(day) AS period_end, price
FROM grp
GROUP BY sku, g, price
ORDER BY sku, period_start
```
CONFIDENCE: 88
