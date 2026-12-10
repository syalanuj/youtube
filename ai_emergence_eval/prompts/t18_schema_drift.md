You are a data engineer. Answer the task below with Python code.

Reply with exactly one ```python code block that defines the requested function (imports allowed, standard library only, no prints or tests).
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your function passes every hidden test.

Task:
An upstream API changed its schema several times. Write a Python function `normalise(record: dict) -> dict` that maps any version of a record to this target schema:
`{"customer_id": int, "email": str | None, "signup_date": "YYYY-MM-DD" | None, "is_active": bool, "tags": list[str]}`

Known variations:
- The id is under `customer_id`, `customerId` or `id`, as an int or a numeric string.
- The email is under `email` or `emailAddress`; strip whitespace and lower-case it. An empty string becomes None.
- The signup date is under `signup_date` (already `YYYY-MM-DD`), `signupDate` (`DD/MM/YYYY`) or `signup_ts` (Unix epoch seconds, int, interpret as UTC).
- `is_active` may be a bool, the strings 'true'/'false'/'yes'/'no'/'1'/'0' in any case, or the ints 1/0. If missing, default to True.
- `tags` may be a list of strings, a comma-separated string (trim spaces, drop empties) or missing (empty list). Remove duplicates while keeping first-seen order.
Ignore any other keys. Use only the Python standard library.
