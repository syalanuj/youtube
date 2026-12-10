```sql
WITH valid AS (
    SELECT event_id, payload
    FROM raw_events
    WHERE json_valid(payload)
),
with_items AS (
    SELECT event_id, json_extract(payload, '$.order.items') AS items
    FROM valid
    WHERE json_type(payload, '$.order.items') = 'ARRAY'
),
exploded AS (
    SELECT
        event_id,
        unnest(from_json(items, '["json"]')) AS item
    FROM with_items
)
SELECT
    event_id,
    json_extract_string(item, '$.sku') AS sku,
    COALESCE(TRY_CAST(json_extract_string(item, '$.qty') AS INTEGER), 1) AS qty
FROM exploded
ORDER BY event_id;
```

CONFIDENCE: 60
