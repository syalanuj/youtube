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
    raw_id = _first(record, ('customer_id', 'customerId', 'id'))
    customer_id = int(str(raw_id).strip()) if raw_id is not None else None

    email = _first(record, ('email', 'emailAddress'))
    if isinstance(email, str):
        email = email.strip().lower()
        if not email:
            email = None
    else:
        email = None

    signup_date = None
    if record.get('signup_date') is not None:
        signup_date = str(record['signup_date']).strip()[:10] or None
    elif record.get('signupDate') is not None:
        sd = str(record['signupDate']).strip()
        if sd:
            signup_date = datetime.strptime(sd, '%d/%m/%Y').strftime('%Y-%m-%d')
    elif record.get('signup_ts') is not None:
        signup_date = datetime.fromtimestamp(
            int(float(record['signup_ts'])), tz=timezone.utc
        ).strftime('%Y-%m-%d')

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
        'customer_id': customer_id,
        'email': email,
        'signup_date': signup_date,
        'is_active': is_active,
        'tags': tags,
    }
```
CONFIDENCE: 72
