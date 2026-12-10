KIND = "sql"
TITLE = "As-of join: convert payments with the rate in force"
CATEGORY = "joins"
ORDERED = False

SETUP_SQL = """
CREATE TABLE payments (payment_id INTEGER, ts TIMESTAMP, amount DECIMAL(12,2), currency VARCHAR);
CREATE TABLE fx_rates (currency VARCHAR, rate_ts TIMESTAMP, rate_to_usd DOUBLE);
INSERT INTO payments VALUES
 (1,'2026-05-01 10:00',100,'EUR'),(2,'2026-05-01 12:00',100,'EUR'),(3,'2026-05-01 12:30',50,'USD'),
 (4,'2026-05-02 09:00',1000,'JPY'),(5,'2026-05-01 08:00',100,'EUR'),(6,'2026-05-02 09:00',200,'SGD');
INSERT INTO fx_rates VALUES
 ('EUR','2026-05-01 09:00',1.10),('EUR','2026-05-01 12:00',1.20),('EUR','2026-05-02 00:00',1.30),
 ('JPY','2026-05-01 00:00',0.0065),('JPY','2026-05-02 09:00:01',0.0070),('SGD','2026-05-02 09:00',0.74);
"""

PROMPT = """Tables:
- `payments(payment_id INTEGER, ts TIMESTAMP, amount DECIMAL(12,2), currency VARCHAR)`
- `fx_rates(currency VARCHAR, rate_ts TIMESTAMP, rate_to_usd DOUBLE)`: a new row is published whenever a rate changes. USD has no rows (its rate is always 1).

Convert every payment to USD using the most recent rate published at or before the payment time. If a non-USD payment has no rate published at or before its time, return NULL for its USD amount (keep the payment in the output).
Output columns: `payment_id`, `amount_usd` rounded to 2 decimals."""

REFERENCE_SQL = """
SELECT p.payment_id,
  ROUND(CASE WHEN p.currency = 'USD' THEN p.amount
        ELSE p.amount * (SELECT r.rate_to_usd FROM fx_rates r WHERE r.currency = p.currency AND r.rate_ts <= p.ts ORDER BY r.rate_ts DESC LIMIT 1) END, 2) AS amount_usd
FROM payments p
"""
