```sql
WITH days AS (
    SELECT
        r.sku,
        r.rule_id,
        r.priority,
        r.price,
        CAST(g.d AS DATE) AS day
    FROM price_rules r,
         UNNEST(generate_series(r.valid_from, r.valid_to, INTERVAL 1 DAY)) AS g(d)
),
effective AS (
    SELECT sku, day, price
    FROM (
        SELECT
            sku, day, price,
            ROW_NUMBER() OVER (PARTITION BY sku, day
                               ORDER BY priority DESC, rule_id DESC) AS rn
        FROM days
    ) ranked
    WHERE rn = 1
),
islands AS (
    SELECT
        sku,
        day,
        price,
        day - CAST(ROW_NUMBER() OVER (PARTITION BY sku, price ORDER BY day) AS INTEGER) AS grp
    FROM effective
)
SELECT
    sku,
    MIN(day) AS period_start,
    MAX(day) AS period_end,
    price
FROM islands
GROUP BY sku, price, grp
ORDER BY sku, period_start;
```

CONFIDENCE: 75
