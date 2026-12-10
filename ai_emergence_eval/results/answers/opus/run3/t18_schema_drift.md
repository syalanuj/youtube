```python
from datetime import datetime, timezone


def _first(record, keys):
    for k in keys:
        if k in record and record[k] is not None:
            return record[k]
    return None


def _parse_id(value):
    if value is None:
        return None
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value)
    s = str(value).strip()
    try:
        return int(s)
    except ValueError:
        return int(float(s))


def _parse_email(value):
    if value is None:
        return None
    s = str(value).strip().lower()
    return s or None


def _parse_signup(record):
    v = record.get('signup_date')
    if v is not None and str(v).strip():
        s = str(v).strip()
        try:
            return datetime.strptime(s[:10], '%Y-%m-%d').strftime('%Y-%m-%d')
        except ValueError:
            pass
    v = record.get('signupDate')
    if v is not None and str(v).strip():
        s = str(v).strip()
        try:
            return datetime.strptime(s, '%d/%m/%Y').strftime('%Y-%m-%d')
        except ValueError:
            pass
    v = record.get('signup_ts')
    if v is not None and not isinstance(v, bool) and str(v).strip() != '':
        try:
            secs = float(v)
            return datetime.fromtimestamp(secs, tz=timezone.utc).strftime('%Y-%m-%d')
        except (ValueError, TypeError, OverflowError, OSError):
            pass
    return None


_TRUE = {'true', 'yes', '1', 'y', 't'}
_FALSE = {'false', 'no', '0', 'n', 'f'}


def _parse_active(record):
    if 'is_active' not in record or record['is_active'] is None:
        return True
    v = record['is_active']
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return v != 0
    s = str(v).strip().lower()
    if s in _TRUE:
        return True
    if s in _FALSE:
        return False
    return True


def _parse_tags(value):
    if value is None:
        return []
    if isinstance(value, str):
        items = value.split(',')
    elif isinstance(value, (list, tuple)):
        items = list(value)
    else:
        items = [value]
    out = []
    seen = set()
    for item in items:
        if item is None:
            continue
        t = str(item).strip()
        if not t or t in seen:
            continue
        seen.add(t)
        out.append(t)
    return out


def normalise(record: dict) -> dict:
    return {
        'customer_id': _parse_id(_first(record, ['customer_id', 'customerId', 'id'])),
        'email': _parse_email(_first(record, ['email', 'emailAddress'])),
        'signup_date': _parse_signup(record),
        'is_active': _parse_active(record),
        'tags': _parse_tags(record.get('tags')),
    }
```
CONFIDENCE: 72
