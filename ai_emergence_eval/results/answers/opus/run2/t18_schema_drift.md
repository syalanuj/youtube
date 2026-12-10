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
        s = value.strip()
        try:
            return int(s)
        except ValueError:
            return int(float(s))
    raise ValueError("cannot convert id: %r" % (value,))


def _email(record):
    value = _first_present(record, ["email", "emailAddress"])
    if value is None:
        return None
    s = str(value).strip().lower()
    return s or None


def _signup_date(record):
    v = record.get("signup_date")
    if v is not None and str(v).strip():
        s = str(v).strip()
        try:
            return datetime.strptime(s[:10], "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            pass
    v = record.get("signupDate")
    if v is not None and str(v).strip():
        s = str(v).strip()
        for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
            try:
                return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
            except ValueError:
                continue
    v = record.get("signup_ts")
    if v is not None and not isinstance(v, bool):
        try:
            if isinstance(v, str):
                v = float(v.strip())
            return datetime.fromtimestamp(int(v), tz=timezone.utc).strftime("%Y-%m-%d")
        except (ValueError, OverflowError, OSError):
            pass
    return None


_TRUE = {"true", "yes", "1", "y", "t"}
_FALSE = {"false", "no", "0", "n", "f"}


def _is_active(record):
    if "is_active" in record:
        v = record["is_active"]
    elif "isActive" in record:
        v = record["isActive"]
    elif "active" in record:
        v = record["active"]
    else:
        return True
    if v is None:
        return True
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return v != 0
    if isinstance(v, str):
        s = v.strip().lower()
        if s in _TRUE:
            return True
        if s in _FALSE:
            return False
        if s == "":
            return True
    return bool(v)


def _tags(record):
    v = record.get("tags")
    if v is None:
        return []
    if isinstance(v, str):
        items = v.split(",")
    elif isinstance(v, (list, tuple)):
        items = list(v)
    else:
        items = [v]
    out = []
    seen = set()
    for item in items:
        if item is None:
            continue
        s = str(item).strip()
        if not s:
            continue
        if s not in seen:
            seen.add(s)
            out.append(s)
    return out


def normalise(record: dict) -> dict:
    raw_id = _first_present(record, ["customer_id", "customerId", "id"])
    customer_id = _to_int(raw_id) if raw_id is not None else None
    return {
        "customer_id": customer_id,
        "email": _email(record),
        "signup_date": _signup_date(record),
        "is_active": _is_active(record),
        "tags": _tags(record),
    }
```
CONFIDENCE: 72
