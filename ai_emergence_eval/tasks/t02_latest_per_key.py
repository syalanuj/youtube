KIND = "sql"
TITLE = "Deduplicate CDC updates to the latest row per key"
CATEGORY = "dedup"
ORDERED = False

SETUP_SQL = """
CREATE TABLE customer_updates (customer_id INTEGER, email VARCHAR, updated_at TIMESTAMP, ingested_at TIMESTAMP);
INSERT INTO customer_updates VALUES
 (1, 'a@old.com', '2026-01-01 10:00', '2026-01-01 10:05'),
 (1, 'a@new.com', '2026-01-02 10:00', '2026-01-02 10:01'),
 (2, 'b@x.com',   '2026-01-01 09:00', '2026-01-01 09:01'),
 (2, 'b@y.com',   '2026-01-01 09:00', '2026-01-01 11:00'),
 (2, 'b@z.com',   '2026-01-01 08:00', '2026-01-03 00:00'),
 (3, 'c@x.com',   '2026-01-05 00:00', '2026-01-05 00:00'),
 (4, NULL,        '2026-01-06 00:00', '2026-01-06 00:00'),
 (4, 'd@x.com',   '2026-01-04 00:00', '2026-01-04 00:00');
"""

PROMPT = """Table `customer_updates(customer_id INTEGER, email VARCHAR, updated_at TIMESTAMP, ingested_at TIMESTAMP)` holds change records from a CDC feed. A customer can appear many times.

Return exactly one row per customer: the record with the latest `updated_at`. If two records share the same latest `updated_at`, keep the one ingested last (latest `ingested_at`). Keep the chosen record as is, even if its email is NULL.
Output columns: `customer_id`, `email`, `updated_at`."""

REFERENCE_SQL = """
SELECT customer_id, email, updated_at FROM (
  SELECT *, row_number() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, ingested_at DESC) AS rn
  FROM customer_updates) WHERE rn = 1
"""
