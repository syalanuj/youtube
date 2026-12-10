```sql
WITH valid AS (
    SELECT event_id,
           CASE WHEN json_valid(payload) THEN CAST(payload AS JSON) END AS j
    FROM raw_events
    WHERE payload IS NOT NULL
),
items_arr AS (
    SELECT event_id,
           json_extract(j, '$.order.items') AS items
    FROM valid
    WHERE j IS NOT NULL
),
items AS (
    SELECT event_id,
           UNNEST(json_extract(items, '$[*]')) AS item
    FROM items_arr
    WHERE items IS NOT NULL
      AND json_type(items) = 'ARRAY'
)
SELECT event_id,
       json_extract_string(item, '$.sku') AS sku,
       COALESCE(CAST(json_extract_string(item, '$.qty') AS INTEGER), 1) AS qty
FROM items
ORDER BY event_id;
```
CONFIDENCE: 65
