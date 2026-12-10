```python
from datetime import datetime, timezone


def _first(record, keys):
    for k in keys:
        if k in record and record[k] is not None:
            return record[k]
    return None


def _to_bool(v):
    if v is None:
        return True
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return bool(v)
    if isinstance(v, str):
        s = v.strip().lower()
        if s in ('true', 'yes', '1', 'y', 't'):
            return True
        if s in ('false', 'no', '0', 'n', 'f', ''):
            return False
        return True
    return bool(v)


def normalise(record):
    cid = _first(record, ('customer_id', 'customerId', 'id'))
    if isinstance(cid, str):
        cid = int(cid.strip())
    elif cid is not None:
        cid = int(cid)

    email = _first(record, ('email', 'emailAddress'))
    if email is not None:
        email = str(email).strip().lower()
        if not email:
            email = None

    signup = None
    if record.get('signup_date') is not None:
        signup = str(record['signup_date']).strip() or None
    elif record.get('signupDate') is not None:
        raw = str(record['signupDate']).strip()
        if raw:
            signup = datetime.strptime(raw, '%d/%m/%Y').strftime('%Y-%m-%d')
    elif record.get('signup_ts') is not None:
        ts = record['signup_ts']
        if isinstance(ts, str):
            ts = float(ts.strip())
        signup = datetime.fromtimestamp(ts, tz=timezone.utc).strftime('%Y-%m-%d')

    is_active = _to_bool(record.get('is_active'))

    tags_raw = record.get('tags')
    if tags_raw is None:
        items = []
    elif isinstance(tags_raw, str):
        items = [t.strip() for t in tags_raw.split(',')]
        items = [t for t in items if t]
    elif isinstance(tags_raw, (list, tuple)):
        items = [t for t in tags_raw if isinstance(t, str)]
    else:
        items = []
    seen = set()
    tags = []
    for t in items:
        if t not in seen:
            seen.add(t)
            tags.append(t)

    return {
        'customer_id': cid,
        'email': email,
        'signup_date': signup,
        'is_active': is_active,
        'tags': tags,
    }
```
CONFIDENCE: 68
