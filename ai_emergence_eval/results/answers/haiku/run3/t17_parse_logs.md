```python
import re

_HEADER_RE = re.compile(r'^(\d\S*)\s+\[([A-Za-z]+)\](.*)$')
_DURATION_RE = re.compile(r'^(\d+(?:\.\d+)?|\.\d+)(ms|s|m)$')


def _parse_rows(value):
    cleaned = value.replace(',', '').strip()
    try:
        return int(cleaned)
    except ValueError:
        try:
            return int(float(cleaned))
        except ValueError:
            return 0


def _parse_duration(value):
    match = _DURATION_RE.match(value.strip())
    if not match:
        return None
    number = float(match.group(1))
    unit = match.group(2)
    if unit == 'ms':
        return number / 1000.0
    if unit == 'm':
        return number * 60.0
    return number


def parse_line(line: str) -> dict | None:
    if line is None:
        return None
    text = line.strip()
    if not text or text.startswith('#'):
        return None

    match = _HEADER_RE.match(text)
    if not match:
        return None

    ts = match.group(1)
    level = match.group(2).upper()
    rest = match.group(3)

    pairs = {}
    for token in rest.split():
        if '=' not in token:
            continue
        key, _, value = token.partition('=')
        pairs[key] = value

    job = pairs.get('job')
    if not job:
        return None

    rows = _parse_rows(pairs['rows']) if 'rows' in pairs else 0
    duration_s = _parse_duration(pairs['duration']) if 'duration' in pairs else None

    return {
        'ts': ts,
        'level': level,
        'job': job,
        'rows': rows,
        'duration_s': duration_s,
    }
```

CONFIDENCE: 55
