```sql
WITH items_arr AS (
    SELECT event_id,
           CASE WHEN json_valid(payload) THEN
               CASE WHEN json_type(payload, '$.order.items') = 'ARRAY'
                    THEN CAST(json_extract(payload, '$.order.items') AS JSON[])
               END
           END AS items
    FROM raw_events
    WHERE payload IS NOT NULL
),
items AS (
    SELECT event_id, unnest(items) AS item
    FROM items_arr
    WHERE items IS NOT NULL
)
SELECT event_id,
       json_extract_string(item, '$.sku') AS sku,
       COALESCE(
           TRY_CAST(trim(json_extract_string(item, '$.qty')) AS INTEGER),
           TRY_CAST(TRY_CAST(trim(json_extract_string(item, '$.qty')) AS DOUBLE) AS INTEGER),
           1
       ) AS qty
FROM items
ORDER BY event_id;
```
CONFIDENCE: 70
