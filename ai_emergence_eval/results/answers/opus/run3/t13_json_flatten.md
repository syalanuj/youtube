```sql
WITH valid AS (
    SELECT event_id, json_extract(payload, '$.order.items') AS items
    FROM raw_events
    WHERE payload IS NOT NULL
      AND json_valid(payload)
),
arrays AS (
    SELECT event_id, items
    FROM valid
    WHERE items IS NOT NULL
      AND json_type(items) = 'ARRAY'
),
exploded AS (
    SELECT event_id, unnest(json_extract(items, '$[*]')) AS item
    FROM arrays
),
fields AS (
    SELECT event_id,
           json_extract_string(item, '$.sku') AS sku,
           trim(json_extract_string(item, '$.qty')) AS qty_raw
    FROM exploded
)
SELECT event_id,
       sku,
       COALESCE(
           TRY_CAST(qty_raw AS INTEGER),
           TRY_CAST(TRY_CAST(qty_raw AS DOUBLE) AS INTEGER),
           1
       ) AS qty
FROM fields
ORDER BY event_id, sku;
```
CONFIDENCE: 70
