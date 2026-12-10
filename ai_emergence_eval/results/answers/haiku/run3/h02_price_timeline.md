```sql
WITH pts AS (
    SELECT sku, valid_from AS d FROM price_rules
    UNION
    SELECT sku, valid_to + 1 AS d FROM price_rules
),
segs AS (
    SELECT
        sku,
        d AS seg_start,
        LEAD(d) OVER (PARTITION BY sku ORDER BY d) - 1 AS seg_end
    FROM pts
),
eff AS (
    SELECT
        s.sku,
        s.seg_start,
        s.seg_end,
        r.price,
        ROW_NUMBER() OVER (
            PARTITION BY s.sku, s.seg_start
            ORDER BY r.priority DESC, r.rule_id DESC
        ) AS rn
    FROM segs s
    JOIN price_rules r
      ON r.sku = s.sku
     AND r.valid_from <= s.seg_start
     AND r.valid_to   >= s.seg_start
    WHERE s.seg_end IS NOT NULL
      AND s.seg_end >= s.seg_start
),
picked AS (
    SELECT sku, seg_start, seg_end, price
    FROM eff
    WHERE rn = 1
),
flagged AS (
    SELECT
        sku,
        seg_start,
        seg_end,
        price,
        CASE
            WHEN LAG(seg_end) OVER (PARTITION BY sku ORDER BY seg_start) = seg_start - 1
             AND LAG(price)   OVER (PARTITION BY sku ORDER BY seg_start) = price
            THEN 0 ELSE 1
        END AS new_grp
    FROM picked
),
grp AS (
    SELECT
        *,
        SUM(new_grp) OVER (PARTITION BY sku ORDER BY seg_start) AS g
    FROM flagged
)
SELECT
    sku,
    MIN(seg_start) AS period_start,
    MAX(seg_end)   AS period_end,
    price
FROM grp
GROUP BY sku, g, price
ORDER BY sku, period_start;
```

CONFIDENCE: 75
