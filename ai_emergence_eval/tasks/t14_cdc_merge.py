KIND = "sql"
TITLE = "Apply a CDC batch (upserts and deletes) to a table"
CATEGORY = "incremental"
ORDERED = False

SETUP_SQL = """
CREATE TABLE target (id INTEGER, name VARCHAR, price DECIMAL(10,2));
CREATE TABLE staging (id INTEGER, name VARCHAR, price DECIMAL(10,2), op VARCHAR, seq INTEGER);
INSERT INTO target VALUES (1,'pen',1.50),(2,'ink',3.00),(3,'pad',2.00),(4,'cap',0.50);
INSERT INTO staging VALUES
 (2,'ink',3.50,'U',10),(2,'ink',3.75,'U',12),(3,NULL,NULL,'D',11),(5,'box',9.00,'I',13),
 (6,'tape',1.00,'I',14),(6,NULL,NULL,'D',15),(4,NULL,NULL,'D',16),(4,'cap',0.60,'I',17),(7,'glue',2.00,'U',18);
"""

PROMPT = """Table `target(id, name, price)` is the current state. Table `staging(id, name, price, op, seq)` is a batch of change events: `op` is 'I' (insert), 'U' (update) or 'D' (delete), and `seq` is a global ordering. A key can appear several times in the batch. An update for a key that does not exist yet must be treated as an insert.

Write a SELECT that returns what `target` should contain after applying the whole batch. Only the last event per key matters.
Output columns: `id`, `name`, `price`."""

REFERENCE_SQL = """
WITH last AS (SELECT * FROM (SELECT *, row_number() OVER (PARTITION BY id ORDER BY seq DESC) rn FROM staging) WHERE rn = 1)
SELECT t.id, t.name, t.price FROM target t WHERE t.id NOT IN (SELECT id FROM last)
UNION ALL SELECT id, name, price FROM last WHERE op IN ('I','U')
"""
