```python
import re

_HEADER = re.compile(
    r'^(\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?)'
    r'\s+\[([A-Za-z]+)\](.*)$'
)
_DURATION = re.compile(r'^(\d+(?:\.\d+)?)(ms|s|m)$')


def parse_line(line: str) -> dict | None:
    if not isinstance(line, str):
        return None
    s = line.strip()
    if not s or s.startswith('#'):
        return None
    m = _HEADER.match(s)
    if not m:
        return None
    ts, level, rest = m.group(1), m.group(2).upper(), m.group(3)

    fields = {}
    for tok in rest.split():
        if '=' in tok:
            k, v = tok.split('=', 1)
            fields[k] = v

    job = fields.get('job')
    if not job:
        return None

    rows = 0
    if 'rows' in fields:
        raw = fields['rows'].replace(',', '')
        try:
            rows = int(raw)
        except ValueError:
            try:
                rows = int(float(raw))
            except ValueError:
                rows = 0

    duration_s = None
    if 'duration' in fields:
        d = _DURATION.match(fields['duration'])
        if d:
            val = float(d.group(1))
            unit = d.group(2)
            if unit == 'ms':
                duration_s = val / 1000.0
            elif unit == 'm':
                duration_s = val * 60.0
            else:
                duration_s = val

    return {
        'ts': ts,
        'level': level,
        'job': job,
        'rows': rows,
        'duration_s': duration_s,
    }
```
CONFIDENCE: 50
