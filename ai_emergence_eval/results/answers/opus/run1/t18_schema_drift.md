```python
from datetime import datetime, timezone


def _first_present(record, keys):
    for k in keys:
        if k in record and record[k] is not None:
            return record[k]
    return None


def _to_int(value):
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value)
    if isinstance(value, str):
        v = value.strip()
        try:
            return int(v)
        except ValueError:
            return int(float(v))
    raise ValueError("cannot convert id: %r" % (value,))


def _norm_email(value):
    if value is None:
        return None
    v = str(value).strip().lower()
    return v or None


def _norm_signup(record):
    v = record.get('signup_date')
    if v is not None and str(v).strip():
        v = str(v).strip()
        try:
            return datetime.strptime(v[:10], '%Y-%m-%d').strftime('%Y-%m-%d')
        except ValueError:
            return v
    v = record.get('signupDate')
    if v is not None and str(v).strip():
        v = str(v).strip()
        return datetime.strptime(v, '%d/%m/%Y').strftime('%Y-%m-%d')
    v = record.get('signup_ts')
    if v is not None and not (isinstance(v, str) and not v.strip()):
        if isinstance(v, str):
            v = float(v.strip())
        return datetime.fromtimestamp(int(v), tz=timezone.utc).strftime('%Y-%m-%d')
    return None


def _norm_active(record):
    if 'is_active' not in record or record['is_active'] is None:
        return True
    v = record['is_active']
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return v != 0
    if isinstance(v, str):
        s = v.strip().lower()
        if s in ('true', 'yes', '1', 'y', 't'):
            return True
        if s in ('false', 'no', '0', 'n', 'f'):
            return False
        if s == '':
            return True
    return bool(v)


def _norm_tags(value):
    if value is None:
        return []
    if isinstance(value, str):
        items = value.split(',')
    elif isinstance(value, (list, tuple)):
        items = value
    else:
        items = [value]
    out = []
    seen = set()
    for t in items:
        if t is None:
            continue
        s = str(t).strip()
        if not s or s in seen:
            continue
        seen.add(s)
        out.append(s)
    return out


def normalise(record: dict) -> dict:
    raw_id = _first_present(record, ('customer_id', 'customerId', 'id'))
    customer_id = _to_int(raw_id) if raw_id is not None else None
    email = _norm_email(_first_present(record, ('email', 'emailAddress')))
    return {
        'customer_id': customer_id,
        'email': email,
        'signup_date': _norm_signup(record),
        'is_active': _norm_active(record),
        'tags': _norm_tags(record.get('tags')),
    }
```
CONFIDENCE: 75
