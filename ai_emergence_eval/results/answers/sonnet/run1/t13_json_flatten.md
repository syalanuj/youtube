```sql
WITH parsed AS (
  SELECT event_id,
         TRY(json_extract(payload, '$.order.items')) AS items
  FROM raw_events
  WHERE TRY(json_valid(payload)) IS TRUE
),
arrs AS (
  SELECT event_id, items
  FROM parsed
  WHERE items IS NOT NULL AND json_type(items) = 'ARRAY'
),
x AS (
  SELECT event_id, UNNEST(CAST(items AS JSON[])) AS item
  FROM arrs
)
SELECT event_id,
       json_extract_string(item, '$.sku') AS sku,
       COALESCE(TRY_CAST(json_extract_string(item, '$.qty') AS INTEGER), 1) AS qty
FROM x
ORDER BY event_id
```
CONFIDENCE: 65
