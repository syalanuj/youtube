You are a data engineer. Answer the task below with Python code.

Reply with exactly one ```python code block that defines the requested function (imports allowed, standard library only, no prints or tests).
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your function passes every hidden test.

Task:
Write a Python function `parse_csv(text: str) -> list[list[str]]` without using the `csv` module (or any other parsing library).

Rules (a strict subset of RFC 4180):
- Records are separated by `\n` or `\r\n`. A trailing line break at the very end of the text does not create an extra record.
- Fields are separated by commas. Fields are returned as strings, exactly as written (no trimming).
- A field may be enclosed in double quotes. Inside a quoted field, commas and line breaks are part of the value, and a doubled quote `""` stands for one `"`. A `\r\n` inside a quoted field is kept as-is.
- An empty line in the middle of the text is a record with one empty field: `[""]`.
- Empty input returns `[]`.
- If a quoted field is never closed, raise `ValueError`.
Use only the Python standard library.
