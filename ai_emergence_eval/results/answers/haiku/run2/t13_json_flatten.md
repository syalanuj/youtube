```sql
WITH parsed AS (
  SELECT event_id, TRY_CAST(payload AS JSON) AS j
  FROM raw_events
),
arr AS (
  SELECT event_id,
         from_json(json_extract(j, '$.order.items'), '["JSON"]') AS items
  FROM parsed
  WHERE j IS NOT NULL
    AND json_type(j, '$.order.items') = 'ARRAY'
)
SELECT a.event_id,
       json_extract_string(u.it, '$.sku') AS sku,
       COALESCE(TRY_CAST(json_extract_string(u.it, '$.qty') AS INTEGER), 1) AS qty
FROM arr a,
     UNNEST(a.items) AS u(it);
```
CONFIDENCE: 55
