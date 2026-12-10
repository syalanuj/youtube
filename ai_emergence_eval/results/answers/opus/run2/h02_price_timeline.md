```sql
WITH bounds AS (
    SELECT sku, valid_from AS b FROM price_rules
    UNION
    SELECT sku, CAST(valid_to + INTERVAL 1 DAY AS DATE) AS b FROM price_rules
),
segs AS (
    SELECT sku, b AS seg_start,
           CAST(LEAD(b) OVER (PARTITION BY sku ORDER BY b) - INTERVAL 1 DAY AS DATE) AS seg_end
    FROM bounds
),
winners AS (
    SELECT s.sku, s.seg_start, s.seg_end, r.price
    FROM segs s
    JOIN price_rules r
      ON r.sku = s.sku
     AND r.valid_from <= s.seg_start
     AND r.valid_to >= s.seg_end
    WHERE s.seg_end IS NOT NULL
    QUALIFY ROW_NUMBER() OVER (
        PARTITION BY s.sku, s.seg_start
        ORDER BY r.priority DESC, r.rule_id DESC
    ) = 1
),
flagged AS (
    SELECT *,
        CASE WHEN LAG(seg_end) OVER w IS NOT NULL
              AND CAST(LAG(seg_end) OVER w + INTERVAL 1 DAY AS DATE) = seg_start
              AND LAG(price) OVER w = price
             THEN 0 ELSE 1 END AS new_grp
    FROM winners
    WINDOW w AS (PARTITION BY sku ORDER BY seg_start)
),
grouped AS (
    SELECT *, SUM(new_grp) OVER (PARTITION BY sku ORDER BY seg_start
                                 ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS grp
    FROM flagged
)
SELECT sku,
       MIN(seg_start) AS period_start,
       MAX(seg_end) AS period_end,
       ANY_VALUE(price) AS price
FROM grouped
GROUP BY sku, grp
ORDER BY sku, period_start
```
CONFIDENCE: 85
