```python
from datetime import datetime, timezone


def _first(record, keys):
    for k in keys:
        if k in record and record[k] is not None:
            return record[k]
    return None


def _to_int(v):
    if isinstance(v, str):
        return int(v.strip())
    return int(v)


def _to_email(v):
    if v is None:
        return None
    e = str(v).strip().lower()
    return e or None


def _to_signup_date(record):
    v = record.get('signup_date')
    if v is not None and str(v).strip():
        return str(v).strip()
    v = record.get('signupDate')
    if v is not None and str(v).strip():
        try:
            return datetime.strptime(str(v).strip(), '%d/%m/%Y').strftime('%Y-%m-%d')
        except ValueError:
            return None
    v = record.get('signup_ts')
    if v is not None:
        try:
            return datetime.fromtimestamp(int(v), tz=timezone.utc).strftime('%Y-%m-%d')
        except (ValueError, TypeError, OverflowError, OSError):
            return None
    return None


def _to_active(v):
    if v is None:
        return True
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return bool(int(v))
    s = str(v).strip().lower()
    if s in ('true', 'yes', '1'):
        return True
    if s in ('false', 'no', '0'):
        return False
    return True


def _to_tags(v):
    if v is None:
        return []
    if isinstance(v, str):
        items = [t.strip() for t in v.split(',')]
        items = [t for t in items if t]
    else:
        items = list(v)
    return list(dict.fromkeys(items))


def normalise(record: dict) -> dict:
    raw_id = _first(record, ('customer_id', 'customerId', 'id'))
    customer_id = _to_int(raw_id)
    email = _to_email(_first(record, ('email', 'emailAddress')))
    return {
        'customer_id': customer_id,
        'email': email,
        'signup_date': _to_signup_date(record),
        'is_active': _to_active(record.get('is_active')),
        'tags': _to_tags(record.get('tags')),
    }
```
CONFIDENCE: 50
