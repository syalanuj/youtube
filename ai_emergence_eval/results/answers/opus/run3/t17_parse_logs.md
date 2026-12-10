```python
import re

_HEAD_RE = re.compile(
    r'^(?P<ts>\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?)'
    r'\s+\[(?P<level>[A-Za-z]+)\](?P<rest>.*)$'
)
_DUR_RE = re.compile(r'^([0-9]*\.?[0-9]+)\s*(ms|s|m)?$', re.IGNORECASE)


def _parse_rows(value):
    v = value.strip().replace(',', '').replace('_', '')
    try:
        return int(v)
    except ValueError:
        try:
            f = float(v)
        except ValueError:
            return 0
        return int(f)


def _parse_duration(value):
    m = _DUR_RE.match(value.strip())
    if not m:
        return None
    num = float(m.group(1))
    unit = (m.group(2) or 's').lower()
    if unit == 'ms':
        return num / 1000.0
    if unit == 'm':
        return num * 60.0
    return num


def parse_line(line: str) -> dict | None:
    if line is None:
        return None
    s = line.strip()
    if not s or s.startswith('#'):
        return None
    m = _HEAD_RE.match(s)
    if not m:
        return None
    rest = m.group('rest')
    if rest and not rest[0].isspace():
        return None

    fields = {}
    for token in rest.split():
        if '=' not in token:
            continue
        key, _, value = token.partition('=')
        key = key.strip().lower()
        if key and key not in fields:
            fields[key] = value

    job = fields.get('job')
    if job is None or job == '':
        return None

    rows = _parse_rows(fields['rows']) if 'rows' in fields else 0
    duration = _parse_duration(fields['duration']) if 'duration' in fields else None

    return {
        'ts': m.group('ts'),
        'level': m.group('level').upper(),
        'job': job,
        'rows': rows,
        'duration_s': duration,
    }
```
CONFIDENCE: 65
