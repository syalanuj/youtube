```python
import re

_LINE_RE = re.compile(
    r'^(\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?)\s+\[([A-Za-z]+)\]\s*(.*)$'
)
_DURATION_RE = re.compile(r'^(\d+(?:\.\d+)?)(ms|s|m)$', re.IGNORECASE)


def _parse_duration(value):
    match = _DURATION_RE.match(value.strip())
    if not match:
        return None
    number = float(match.group(1))
    unit = match.group(2).lower()
    if unit == 'ms':
        return number / 1000.0
    if unit == 'm':
        return number * 60.0
    return number


def _parse_rows(value):
    try:
        return int(value.replace(',', '').strip())
    except ValueError:
        return 0


def parse_line(line: str) -> dict | None:
    if line is None:
        return None
    text = line.strip()
    if not text or text.startswith('#'):
        return None

    match = _LINE_RE.match(text)
    if not match:
        return None

    ts, level, rest = match.group(1), match.group(2).upper(), match.group(3)

    fields = {}
    for token in rest.split():
        if '=' not in token:
            continue
        key, value = token.split('=', 1)
        fields[key] = value

    job = fields.get('job')
    if job is None or job == '':
        return None

    rows = _parse_rows(fields['rows']) if 'rows' in fields else 0
    duration_s = _parse_duration(fields['duration']) if 'duration' in fields else None

    return {
        'ts': ts,
        'level': level,
        'job': job,
        'rows': rows,
        'duration_s': duration_s,
    }
```

CONFIDENCE: 45
