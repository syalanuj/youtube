```sql
WITH days AS (
  SELECT rule_id, sku, priority, price,
         CAST(UNNEST(generate_series(valid_from, valid_to, INTERVAL 1 DAY)) AS DATE) AS day
  FROM price_rules
),
best AS (
  SELECT sku, day, price
  FROM days
  QUALIFY ROW_NUMBER() OVER (PARTITION BY sku, day ORDER BY priority DESC, rule_id DESC) = 1
),
flagged AS (
  SELECT sku, day, price,
         CASE WHEN LAG(day) OVER (PARTITION BY sku ORDER BY day) = day - 1
                   AND LAG(price) OVER (PARTITION BY sku ORDER BY day) = price
              THEN 0 ELSE 1 END AS new_grp
  FROM best
),
grp AS (
  SELECT sku, day, price,
         SUM(new_grp) OVER (PARTITION BY sku ORDER BY day) AS g
  FROM flagged
)
SELECT sku,
       MIN(day) AS period_start,
       MAX(day) AS period_end,
       price
FROM grp
GROUP BY sku, g, price
ORDER BY sku, period_start
```
CONFIDENCE: 85
