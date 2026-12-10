```sql
WITH bounds AS (
  SELECT sku, valid_from AS d FROM price_rules
  UNION
  SELECT sku, valid_to + 1 AS d FROM price_rules
),
elem AS (
  SELECT sku, d AS s, LEAD(d) OVER (PARTITION BY sku ORDER BY d) - 1 AS e
  FROM bounds
),
elem2 AS (
  SELECT sku, s, e FROM elem WHERE e IS NOT NULL AND e >= s
),
winner AS (
  SELECT sku, s, e, price FROM (
    SELECT e2.sku, e2.s, e2.e, r.price,
           ROW_NUMBER() OVER (PARTITION BY e2.sku, e2.s
                              ORDER BY r.priority DESC, r.rule_id DESC) AS rn
    FROM elem2 e2
    JOIN price_rules r
      ON r.sku = e2.sku
     AND r.valid_from <= e2.s
     AND r.valid_to   >= e2.e
  ) ranked
  WHERE rn = 1
),
flagged AS (
  SELECT sku, s, e, price,
         CASE WHEN LAG(e) OVER (PARTITION BY sku ORDER BY s) + 1 = s
               AND LAG(price) OVER (PARTITION BY sku ORDER BY s) = price
              THEN 0 ELSE 1 END AS newgrp
  FROM winner
),
grouped AS (
  SELECT sku, s, e, price,
         SUM(newgrp) OVER (PARTITION BY sku ORDER BY s) AS grp
  FROM flagged
)
SELECT sku,
       MIN(s) AS period_start,
       MAX(e) AS period_end,
       price
FROM grouped
GROUP BY sku, grp, price
ORDER BY sku, period_start;
```

CONFIDENCE: 82
