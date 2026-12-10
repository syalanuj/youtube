KIND = "sql"
TITLE = "Recursive org chart: depth and top manager"
CATEGORY = "recursive"
ORDERED = False

SETUP_SQL = """
CREATE TABLE employees (id INTEGER, name VARCHAR, manager_id INTEGER);
INSERT INTO employees VALUES
 (1,'Ana',NULL),(2,'Ben',1),(3,'Cy',1),(4,'Di',2),(5,'Ed',4),(6,'Flo',NULL),(7,'Gus',6),(8,'Hal',5);
"""

PROMPT = """Table `employees(id INTEGER, name VARCHAR, manager_id INTEGER)`; `manager_id` is NULL for people at the top of a reporting tree. There can be several separate trees.

For every employee return their depth (top of tree = 0), the id of the person at the top of their tree, and the number of people who report to them directly or indirectly.
Output columns: `id`, `depth`, `top_id`, `reports_total`."""

REFERENCE_SQL = """
WITH RECURSIVE t(id, depth, top_id) AS (
  SELECT id, 0, id FROM employees WHERE manager_id IS NULL
  UNION ALL SELECT e.id, t.depth + 1, t.top_id FROM employees e JOIN t ON e.manager_id = t.id),
anc(id, ancestor) AS (
  SELECT id, manager_id FROM employees WHERE manager_id IS NOT NULL
  UNION ALL SELECT a.id, e.manager_id FROM anc a JOIN employees e ON e.id = a.ancestor WHERE e.manager_id IS NOT NULL)
SELECT t.id, t.depth, t.top_id, (SELECT COUNT(*) FROM anc WHERE anc.ancestor = t.id) AS reports_total FROM t
"""
