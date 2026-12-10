```sql
WITH p AS (
  SELECT event_id, TRY_CAST(payload AS JSON) AS j
  FROM raw_events
),
it AS (
  SELECT event_id,
         unnest(from_json(
           CASE WHEN j IS NOT NULL AND json_type(json_extract(j, '$.order.items')) = 'ARRAY'
                THEN json_extract(j, '$.order.items') END,
           '["JSON"]')) AS item
  FROM p
)
SELECT event_id,
       json_extract_string(item, '$.sku') AS sku,
       COALESCE(TRY_CAST(TRY_CAST(json_extract_string(item, '$.qty') AS DOUBLE) AS INTEGER), 1) AS qty
FROM it
ORDER BY event_id;
```
CONFIDENCE: 70
