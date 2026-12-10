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
    return bool(v)


def normalise(record):
    cid = _first(record, ('customer_id', 'customerId', 'id'))
    if isinstance(cid, str):
        cid = int(cid.strip())
    elif cid is not None:
        cid = int(cid)

    email = _first(record, ('email', 'emailAddress'))
    if isinstance(email, str):
        email = email.strip().lower()
        if not email:
            email = None
    else:
        email = None

    signup = None
    if record.get('signup_date') is not None:
        signup = str(record['signup_date'])
    elif record.get('signupDate') is not None:
        signup = datetime.strptime(str(record['signupDate']).strip(), '%d/%m/%Y').strftime('%Y-%m-%d')
    elif record.get('signup_ts') is not None:
        signup = datetime.fromtimestamp(int(record['signup_ts']), tz=timezone.utc).strftime('%Y-%m-%d')

    is_active = _to_bool(record.get('is_active'))

    tags = record.get('tags')
    if tags is None:
        items = []
    elif isinstance(tags, str):
        items = [t.strip() for t in tags.split(',')]
    else:
        items = [t for t in tags if t is not None]
    out = []
    seen = set()
    for t in items:
        if isinstance(t, str) and not t.strip() and isinstance(tags, str):
            continue
        if t == '':
            continue
        if t not in seen:
            seen.add(t)
            out.append(t)

    return {
        'customer_id': cid,
        'email': email,
        'signup_date': signup,
        'is_active': is_active,
        'tags': out,
    }
```
CONFIDENCE: 72
