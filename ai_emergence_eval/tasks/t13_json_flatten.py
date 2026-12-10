KIND = "sql"
TITLE = "Flatten nested JSON events and skip malformed rows"
CATEGORY = "semi-structured"
ORDERED = False

SETUP_SQL = """
CREATE TABLE raw_events (event_id INTEGER, payload VARCHAR);
INSERT INTO raw_events VALUES
 (1, '{"order":{"items":[{"sku":"A","qty":2},{"sku":"B","qty":1}]}}'),
 (2, '{"order":{"items":[]}}'),
 (3, '{"order":{}}'),
 (4, '{"order":{"items":[{"sku":"C","qty":"3"}]}}'),
 (5, 'not json at all'),
 (6, '{"order":{"items":[{"sku":"A"}]}}');
"""

PROMPT = """Table `raw_events(event_id INTEGER, payload VARCHAR)`. `payload` should be JSON like `{"order":{"items":[{"sku":"A","qty":2}, ...]}}`, but the feed is messy: some payloads are not valid JSON, some have no items array, `qty` is sometimes a string, and sometimes missing.

Return one row per item. Skip events whose payload is not valid JSON or has no items. Cast qty to INTEGER; when qty is missing use 1.
Output columns: `event_id`, `sku`, `qty`."""

REFERENCE_SQL = """
WITH ok AS (SELECT event_id, CAST(payload AS JSON) AS j FROM raw_events WHERE json_valid(payload)),
it AS (SELECT event_id, unnest(CAST(json_extract(j, '$.order.items') AS JSON[])) AS item FROM ok WHERE json_extract(j, '$.order.items') IS NOT NULL)
SELECT event_id, json_extract_string(item, '$.sku') AS sku, COALESCE(CAST(json_extract_string(item, '$.qty') AS INTEGER), 1) AS qty FROM it
"""
