```python
import re

_HEAD = re.compile(
    r'^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?)\s+\[([A-Za-z]+)\](?:\s+(.*))?$'
)
_DUR = re.compile(r'^(\d+(?:\.\d+)?|\.\d+)\s*(ms|s|m)$', re.IGNORECASE)


def parse_line(line):
    if line is None:
        return None
    s = line.strip()
    if not s or s.startswith('#'):
        return None
    m = _HEAD.match(s)
    if not m:
        return None
    ts = m.group(1)
    level = m.group(2).upper()
    rest = m.group(3) or ''
    fields = {}
    for tok in rest.split():
        if '=' not in tok:
            continue
        k, _, v = tok.partition('=')
        if k not in fields:
            fields[k] = v
    job = fields.get('job')
    if not job:
        return None
    rows = 0
    if 'rows' in fields:
        try:
            rows = int(fields['rows'].replace(',', ''))
        except ValueError:
            rows = 0
    duration = None
    d = fields.get('duration')
    if d is not None:
        dm = _DUR.match(d)
        if dm:
            val = float(dm.group(1))
            unit = dm.group(2).lower()
            if unit == 'ms':
                duration = val / 1000.0
            elif unit == 'm':
                duration = val * 60.0
            else:
                duration = val
    return {
        'ts': ts,
        'level': level,
        'job': job,
        'rows': rows,
        'duration_s': duration,
    }
```
CONFIDENCE: 72
