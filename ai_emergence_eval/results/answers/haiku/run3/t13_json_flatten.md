```sql
WITH valid_items AS (
    SELECT
        event_id,
        UNNEST(CAST(json_extract(payload, '$.order.items') AS JSON[])) AS item
    FROM raw_events
    WHERE json_valid(payload)
      AND json_type(payload, '$.order.items') = 'ARRAY'
)
SELECT
    event_id,
    json_extract_string(item, '$.sku') AS sku,
    COALESCE(
        TRY_CAST(TRY_CAST(json_extract_string(item, '$.qty') AS DOUBLE) AS INTEGER),
        1
    ) AS qty
FROM valid_items;
```

CONFIDENCE: 60
