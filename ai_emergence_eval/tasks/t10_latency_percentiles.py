KIND = "sql"
TITLE = "Latency percentiles per endpoint"
CATEGORY = "aggregation"
ORDERED = False

SETUP_SQL = """
CREATE TABLE requests (endpoint VARCHAR, status_code INTEGER, latency_ms DOUBLE);
INSERT INTO requests VALUES
 ('/a',200,10),('/a',200,20),('/a',200,30),('/a',200,40),('/a',500,1000),('/a',201,50),
 ('/b',200,5),('/b',404,7),('/b',200,15),('/b',503,900),
 ('/c',500,100),('/c',502,200);
"""

PROMPT = """Table `requests(endpoint VARCHAR, status_code INTEGER, latency_ms DOUBLE)`.

For each endpoint, compute the median and the 90th percentile latency of successful requests only (status 2xx), using continuous (linearly interpolated) percentiles. Also return the error rate: the share of all the endpoint's requests with status 500 or above. Endpoints with no successful requests must still appear, with NULL percentiles.
Output columns: `endpoint`, `p50_ms`, `p90_ms`, `error_rate`, all numbers rounded to 2 decimals."""

REFERENCE_SQL = """
SELECT endpoint,
  ROUND(quantile_cont(latency_ms, 0.5) FILTER (WHERE status_code BETWEEN 200 AND 299), 2) AS p50_ms,
  ROUND(quantile_cont(latency_ms, 0.9) FILTER (WHERE status_code BETWEEN 200 AND 299), 2) AS p90_ms,
  ROUND(AVG(CASE WHEN status_code >= 500 THEN 1.0 ELSE 0.0 END), 2) AS error_rate
FROM requests GROUP BY endpoint
"""
