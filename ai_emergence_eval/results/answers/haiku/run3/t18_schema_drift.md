```python
from datetime import datetime, timezone


def _to_int(value):
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value)
    return int(str(value).strip())


def _normalise_email(record):
    raw = record.get('email')
    if raw is None:
        raw = record.get('emailAddress')
    if raw is None:
        return None
    text = str(raw).strip().lower()
    return text or None


def _normalise_date(record):
    value = record.get('signup_date')
    if value is not None and str(value).strip():
        return str(value).strip()

    value = record.get('signupDate')
    if value is not None and str(value).strip():
        parsed = datetime.strptime(str(value).strip(), '%d/%m/%Y')
        return parsed.date().isoformat()

    value = record.get('signup_ts')
    if value is not None and str(value).strip():
        epoch = int(float(value))
        return datetime.fromtimestamp(epoch, tz=timezone.utc).date().isoformat()

    return None


def _normalise_active(record):
    if 'is_active' not in record:
        return True
    value = record['is_active']
    if isinstance(value, bool):
        return value
    if isinstance(value, int):
        return value != 0
    if isinstance(value, float):
        return value != 0.0
    if isinstance(value, str):
        text = value.strip().lower()
        if text in ('true', 'yes', '1'):
            return True
        if text in ('false', 'no', '0'):
            return False
    return True


def _normalise_tags(record):
    value = record.get('tags')
    if value is None:
        return []
    if isinstance(value, str):
        items = value.split(',')
    else:
        items = list(value)
    result = []
    seen = set()
    for item in items:
        text = str(item).strip()
        if not text or text in seen:
            continue
        seen.add(text)
        result.append(text)
    return result


def normalise(record: dict) -> dict:
    if 'customer_id' in record and record['customer_id'] is not None:
        raw_id = record['customer_id']
    elif 'customerId' in record and record['customerId'] is not None:
        raw_id = record['customerId']
    else:
        raw_id = record.get('id')

    return {
        'customer_id': _to_int(raw_id),
        'email': _normalise_email(record),
        'signup_date': _normalise_date(record),
        'is_active': _normalise_active(record),
        'tags': _normalise_tags(record),
    }
```

CONFIDENCE: 50
