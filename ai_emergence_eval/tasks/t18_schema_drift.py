KIND = "python"
TITLE = "Normalise records with schema drift"
CATEGORY = "schema"
FUNCTION = "normalise"

PROMPT = """An upstream API changed its schema several times. Write a Python function `normalise(record: dict) -> dict` that maps any version of a record to this target schema:
`{"customer_id": int, "email": str | None, "signup_date": "YYYY-MM-DD" | None, "is_active": bool, "tags": list[str]}`

Known variations:
- The id is under `customer_id`, `customerId` or `id`, as an int or a numeric string.
- The email is under `email` or `emailAddress`; strip whitespace and lower-case it. An empty string becomes None.
- The signup date is under `signup_date` (already `YYYY-MM-DD`), `signupDate` (`DD/MM/YYYY`) or `signup_ts` (Unix epoch seconds, int, interpret as UTC).
- `is_active` may be a bool, the strings 'true'/'false'/'yes'/'no'/'1'/'0' in any case, or the ints 1/0. If missing, default to True.
- `tags` may be a list of strings, a comma-separated string (trim spaces, drop empties) or missing (empty list). Remove duplicates while keeping first-seen order.
Ignore any other keys. Use only the Python standard library."""

TESTS = [
    ({"customer_id": 7, "email": "A@X.com", "signup_date": "2026-01-02", "is_active": True, "tags": ["a", "b"]},
     {"customer_id": 7, "email": "a@x.com", "signup_date": "2026-01-02", "is_active": True, "tags": ["a", "b"]}),
    ({"customerId": "8", "emailAddress": "  b@y.com ", "signupDate": "03/02/2026", "is_active": "No", "tags": "x, y,,x"},
     {"customer_id": 8, "email": "b@y.com", "signup_date": "2026-02-03", "is_active": False, "tags": ["x", "y"]}),
    ({"id": 9, "email": "", "signup_ts": 1767225600, "is_active": 1},
     {"customer_id": 9, "email": None, "signup_date": "2026-01-01", "is_active": True, "tags": []}),
    ({"id": "10", "signup_ts": 1767311999, "is_active": "FALSE", "extra": 1},
     {"customer_id": 10, "email": None, "signup_date": "2026-01-01", "is_active": False, "tags": []}),
    ({"customer_id": "11", "is_active": "0", "tags": []},
     {"customer_id": 11, "email": None, "signup_date": None, "is_active": False, "tags": []}),
    ({"customerId": 12, "tags": " solo "},
     {"customer_id": 12, "email": None, "signup_date": None, "is_active": True, "tags": ["solo"]}),
]

REFERENCE_CODE = '''
from datetime import datetime, timezone
def normalise(r):
    cid = next(r[k] for k in ("customer_id", "customerId", "id") if k in r)
    email = r.get("email", r.get("emailAddress"))
    email = email.strip().lower() if isinstance(email, str) else None
    email = email or None
    if "signup_date" in r: sd = r["signup_date"]
    elif "signupDate" in r: sd = datetime.strptime(r["signupDate"], "%d/%m/%Y").strftime("%Y-%m-%d")
    elif "signup_ts" in r: sd = datetime.fromtimestamp(r["signup_ts"], tz=timezone.utc).strftime("%Y-%m-%d")
    else: sd = None
    a = r.get("is_active", True)
    if isinstance(a, str): a = a.strip().lower() in ("true", "yes", "1")
    else: a = bool(a)
    t = r.get("tags", [])
    if isinstance(t, str): t = [x.strip() for x in t.split(",")]
    out = []
    for x in t:
        if x and x not in out: out.append(x)
    return {"customer_id": int(cid), "email": email, "signup_date": sd, "is_active": a, "tags": out}
'''
