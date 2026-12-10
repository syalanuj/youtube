```sql
WITH parsed AS (
  SELECT event_id,
         CASE WHEN json_valid(payload) THEN json_extract(payload, '$.order.items') ELSE NULL END AS items
  FROM raw_events
),
arrays AS (
  SELECT event_id,
         CASE WHEN items IS NOT NULL AND json_type(items) = 'ARRAY' THEN items ELSE NULL END AS items
  FROM parsed
),
flat AS (
  SELECT event_id, UNNEST(from_json(items, '["JSON"]')) AS item
  FROM arrays
  WHERE items IS NOT NULL
)
SELECT event_id,
       json_extract_string(item, '$.sku') AS sku,
       COALESCE(CAST(TRY_CAST(json_extract_string(item, '$.qty') AS DOUBLE) AS INTEGER), 1) AS qty
FROM flat
ORDER BY event_id;
```
CONFIDENCE: 70
