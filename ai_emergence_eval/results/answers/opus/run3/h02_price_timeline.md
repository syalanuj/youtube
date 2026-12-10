```sql
WITH bounds AS (
  SELECT sku, valid_from AS b FROM price_rules
  UNION
  SELECT sku, CAST(valid_to + 1 AS DATE) AS b FROM price_rules
),
segs AS (
  SELECT sku, b AS seg_start,
         CAST(LEAD(b) OVER (PARTITION BY sku ORDER BY b) - 1 AS DATE) AS seg_end
  FROM bounds
),
winners AS (
  SELECT s.sku, s.seg_start, s.seg_end, r.price,
         ROW_NUMBER() OVER (PARTITION BY s.sku, s.seg_start ORDER BY r.priority DESC, r.rule_id DESC) AS rn
  FROM segs s
  JOIN price_rules r
    ON r.sku = s.sku
   AND r.valid_from <= s.seg_start
   AND r.valid_to >= s.seg_start
  WHERE s.seg_end IS NOT NULL
),
w AS (
  SELECT sku, seg_start, seg_end, price
  FROM winners
  WHERE rn = 1
),
flagged AS (
  SELECT *,
         CASE
           WHEN LAG(price) OVER (PARTITION BY sku ORDER BY seg_start) = price
            AND CAST(LAG(seg_end) OVER (PARTITION BY sku ORDER BY seg_start) + 1 AS DATE) = seg_start
           THEN 0 ELSE 1
         END AS new_grp
  FROM w
),
grp AS (
  SELECT *,
         SUM(new_grp) OVER (PARTITION BY sku ORDER BY seg_start ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS g
  FROM flagged
)
SELECT sku,
       MIN(seg_start) AS period_start,
       MAX(seg_end) AS period_end,
       ANY_VALUE(price) AS price
FROM grp
GROUP BY sku, g
ORDER BY sku, period_start
```
CONFIDENCE: 82
