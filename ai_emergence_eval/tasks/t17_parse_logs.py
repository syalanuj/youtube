KIND = "python"
TITLE = "Parse messy pipeline log lines"
CATEGORY = "parsing"
FUNCTION = "parse_line"

PROMPT = """Write a Python function `parse_line(line: str) -> dict | None` that parses one line of a pipeline log.

A valid line looks like: `2026-09-01T10:00:00Z [INFO] job=load_orders rows=1200 duration=3.5s`
Rules:
- Return a dict with keys `ts` (the timestamp string as written), `level` (upper case), `job` (str), `rows` (int) and `duration_s` (float, in seconds).
- Fields after the level are `key=value` pairs separated by one or more spaces and can come in any order. Ignore unknown keys.
- `rows` may contain thousands separators (`rows=1,200`). If `rows` is missing, use 0.
- `duration` may be written in seconds (`3.5s`), milliseconds (`350ms`) or minutes (`2m`). If missing, use None.
- The level may be written in any case, e.g. `[warn]`.
- Return None for blank lines, comment lines starting with `#`, and lines that do not start with a timestamp followed by a bracketed level.
- `job` is required; if it is missing, return None.
Use only the Python standard library."""

TESTS = [
    ("2026-09-01T10:00:00Z [INFO] job=load_orders rows=1200 duration=3.5s",
     {"ts": "2026-09-01T10:00:00Z", "level": "INFO", "job": "load_orders", "rows": 1200, "duration_s": 3.5}),
    ("2026-09-01T10:00:01Z [warn] duration=350ms   job=dedup rows=1,200,000",
     {"ts": "2026-09-01T10:00:01Z", "level": "WARN", "job": "dedup", "rows": 1200000, "duration_s": 0.35}),
    ("2026-09-01T10:00:02Z [ERROR] job=export duration=2m owner=anuj",
     {"ts": "2026-09-01T10:00:02Z", "level": "ERROR", "job": "export", "rows": 0, "duration_s": 120.0}),
    ("2026-09-01T10:00:03Z [INFO] job=noop rows=5",
     {"ts": "2026-09-01T10:00:03Z", "level": "INFO", "job": "noop", "rows": 5, "duration_s": None}),
    ("", None),
    ("# comment job=x", None),
    ("INFO job=load rows=1", None),
    ("2026-09-01T10:00:04Z [INFO] rows=10 duration=1s", None),
]

REFERENCE_CODE = '''
import re
def parse_line(line):
    m = re.match(r"^(\\d{4}-\\d{2}-\\d{2}T\\S+)\\s+\\[(\\w+)\\]\\s*(.*)$", line.strip())
    if not m:
        return None
    ts, level, rest = m.groups()
    kv = dict(p.split("=", 1) for p in rest.split() if "=" in p)
    if "job" not in kv:
        return None
    rows = int(kv["rows"].replace(",", "")) if "rows" in kv else 0
    d = kv.get("duration")
    dur = None
    if d is not None:
        if d.endswith("ms"):
            dur = float(d[:-2]) / 1000
        elif d.endswith("s"):
            dur = float(d[:-1])
        elif d.endswith("m"):
            dur = float(d[:-1]) * 60
    return {"ts": ts, "level": level.upper(), "job": kv["job"], "rows": rows, "duration_s": dur}
'''
