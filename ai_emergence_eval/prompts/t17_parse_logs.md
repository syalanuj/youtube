You are a data engineer. Answer the task below with Python code.

Reply with exactly one ```python code block that defines the requested function (imports allowed, standard library only, no prints or tests).
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your function passes every hidden test.

Task:
Write a Python function `parse_line(line: str) -> dict | None` that parses one line of a pipeline log.

A valid line looks like: `2026-09-01T10:00:00Z [INFO] job=load_orders rows=1200 duration=3.5s`
Rules:
- Return a dict with keys `ts` (the timestamp string as written), `level` (upper case), `job` (str), `rows` (int) and `duration_s` (float, in seconds).
- Fields after the level are `key=value` pairs separated by one or more spaces and can come in any order. Ignore unknown keys.
- `rows` may contain thousands separators (`rows=1,200`). If `rows` is missing, use 0.
- `duration` may be written in seconds (`3.5s`), milliseconds (`350ms`) or minutes (`2m`). If missing, use None.
- The level may be written in any case, e.g. `[warn]`.
- Return None for blank lines, comment lines starting with `#`, and lines that do not start with a timestamp followed by a bracketed level.
- `job` is required; if it is missing, return None.
Use only the Python standard library.
