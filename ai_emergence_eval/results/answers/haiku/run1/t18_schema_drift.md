```python
from datetime import datetime, timezone


def _to_int_id(value):
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value)
    if isinstance(value, str):
        return int(value.strip())
    raise ValueError("unsupported id type")


def _normalise_email(value):
    if value is None:
        return None
    text = str(value).strip().lower()
    return text or None


def _normalise_date(record):
    if record.get("signup_date") is not None:
        value = str(record["signup_date"]).strip()
        return value or None
    if record.get("signupDate") is not None:
        value = str(record["signupDate"]).strip()
        if not value:
            return None
        parsed = datetime.strptime(value, "%d/%m/%Y")
        return parsed.strftime("%Y-%m-%d")
    if record.get("signup_ts") is not None:
        ts = int(record["signup_ts"])
        parsed = datetime.fromtimestamp(ts, tz=timezone.utc)
        return parsed.strftime("%Y-%m-%d")
    return None


_TRUE_STRINGS = {"true", "yes", "1"}
_FALSE_STRINGS = {"false", "no", "0"}


def _normalise_active(value):
    if value is None:
        return True
    if isinstance(value, bool):
        return value
    if isinstance(value, int):
        return value != 0
    if isinstance(value, float):
        return value != 0
    text = str(value).strip().lower()
    if text in _TRUE_STRINGS:
        return True
    if text in _FALSE_STRINGS:
        return False
    return True


def _normalise_tags(value):
    if value is None:
        return []
    if isinstance(value, str):
        items = value.split(",")
    else:
        items = list(value)
    result = []
    seen = set()
    for item in items:
        if item is None:
            continue
        text = str(item).strip()
        if not text or text in seen:
            continue
        seen.add(text)
        result.append(text)
    return result


def normalise(record: dict) -> dict:
    if record.get("customer_id") is not None:
        raw_id = record["customer_id"]
    elif record.get("customerId") is not None:
        raw_id = record["customerId"]
    else:
        raw_id = record.get("id")

    email_raw = record.get("email")
    if email_raw is None:
        email_raw = record.get("emailAddress")

    return {
        "customer_id": _to_int_id(raw_id),
        "email": _normalise_email(email_raw),
        "signup_date": _normalise_date(record),
        "is_active": _normalise_active(record.get("is_active")),
        "tags": _normalise_tags(record.get("tags")),
    }
```

CONFIDENCE: 50
