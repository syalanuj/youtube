```python
import re
from typing import Optional

_LINE_RE = re.compile(
    r"^(?P<ts>\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?)"
    r"\s+\[(?P<level>[A-Za-z]+)\]"
    r"(?P<rest>(?:\s.*)?)$"
)

_DURATION_RE = re.compile(r"^(?P<num>[+-]?(?:\d+(?:\.\d*)?|\.\d+))\s*(?P<unit>ms|s|m|sec|secs|min|mins)?$", re.IGNORECASE)


def _parse_duration(value: str):
    m = _DURATION_RE.match(value.strip())
    if not m:
        raise ValueError("bad duration")
    num = float(m.group("num"))
    unit = (m.group("unit") or "s").lower()
    if unit == "ms":
        return num / 1000.0
    if unit in ("m", "min", "mins"):
        return num * 60.0
    return num


def _parse_rows(value: str) -> int:
    cleaned = value.strip().replace(",", "").replace("_", "")
    if not re.fullmatch(r"[+-]?\d+", cleaned):
        raise ValueError("bad rows")
    return int(cleaned)


def parse_line(line: str) -> Optional[dict]:
    if line is None:
        return None
    stripped = line.strip()
    if not stripped or stripped.startswith("#"):
        return None
    m = _LINE_RE.match(stripped)
    if not m:
        return None

    fields = {}
    rest = m.group("rest").strip()
    if rest:
        for token in rest.split():
            if "=" not in token:
                continue
            key, _, value = token.partition("=")
            fields[key.strip().lower()] = value

    job = fields.get("job")
    if job is None or job == "":
        return None

    try:
        rows = _parse_rows(fields["rows"]) if "rows" in fields else 0
        duration = _parse_duration(fields["duration"]) if "duration" in fields else None
    except ValueError:
        return None

    return {
        "ts": m.group("ts"),
        "level": m.group("level").upper(),
        "job": job,
        "rows": rows,
        "duration_s": duration,
    }
```
CONFIDENCE: 70
