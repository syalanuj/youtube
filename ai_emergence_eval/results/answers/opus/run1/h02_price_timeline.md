```sql
WITH days AS (
  SELECT rule_id, sku, priority, price,
         CAST(unnest(generate_series(CAST(valid_from AS TIMESTAMP),
                                     CAST(valid_to AS TIMESTAMP),
                                     INTERVAL 1 DAY)) AS DATE) AS d
  FROM price_rules
  WHERE valid_from <= valid_to
),
eff AS (
  SELECT sku, d, price
  FROM days
  QUALIFY ROW_NUMBER() OVER (PARTITION BY sku, d ORDER BY priority DESC, rule_id DESC) = 1
),
flagged AS (
  SELECT sku, d, price,
         CASE WHEN LAG(d) OVER (PARTITION BY sku ORDER BY d) = d - 1
               AND LAG(price) OVER (PARTITION BY sku ORDER BY d) = price
              THEN 0 ELSE 1 END AS new_grp
  FROM eff
),
grouped AS (
  SELECT sku, d, price,
         SUM(new_grp) OVER (PARTITION BY sku ORDER BY d
                            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS grp
  FROM flagged
)
SELECT sku,
       MIN(d) AS period_start,
       MAX(d) AS period_end,
       ANY_VALUE(price) AS price
FROM grouped
GROUP BY sku, grp
ORDER BY sku, period_start
```
CONFIDENCE: 82
