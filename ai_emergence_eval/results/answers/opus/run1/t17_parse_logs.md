```python
import re

_HEAD_RE = re.compile(
    r'^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?)'
    r'\s+\[([A-Za-z]+)\](?:\s+(.*))?$'
)
_DUR_RE = re.compile(r'^(\d+(?:\.\d+)?|\.\d+)(ms|s|m)$', re.IGNORECASE)


def _parse_duration(value):
    m = _DUR_RE.match(value.strip())
    if not m:
        return None
    num = float(m.group(1))
    unit = m.group(2).lower()
    if unit == 'ms':
        return num / 1000.0
    if unit == 'm':
        return num * 60.0
    return num


def parse_line(line):
    if line is None:
        return None
    s = line.strip()
    if not s or s.startswith('#'):
        return None
    m = _HEAD_RE.match(s)
    if not m:
        return None
    ts, level, rest = m.group(1), m.group(2).upper(), m.group(3) or ''

    fields = {}
    for token in rest.split():
        if '=' not in token:
            continue
        key, value = token.split('=', 1)
        key = key.strip().lower()
        if key not in fields:
            fields[key] = value

    job = fields.get('job')
    if job is None or job == '':
        return None

    rows = 0
    if 'rows' in fields:
        raw = fields['rows'].replace(',', '').replace('_', '').strip()
        try:
            rows = int(raw)
        except ValueError:
            try:
                f = float(raw)
                if f != int(f):
                    return None
                rows = int(f)
            except ValueError:
                return None

    duration_s = None
    if 'duration' in fields:
        duration_s = _parse_duration(fields['duration'])

    return {
        'ts': ts,
        'level': level,
        'job': job,
        'rows': rows,
        'duration_s': duration_s,
    }
```
CONFIDENCE: 72
