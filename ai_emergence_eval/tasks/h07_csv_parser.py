KIND = "python"
TITLE = "Hand-written CSV parser for quoted fields and embedded newlines"
CATEGORY = "hard-parsing"
FUNCTION = "parse_csv"

PROMPT = """Write a Python function `parse_csv(text: str) -> list[list[str]]` without using the `csv` module (or any other parsing library).

Rules (a strict subset of RFC 4180):
- Records are separated by `\\n` or `\\r\\n`. A trailing line break at the very end of the text does not create an extra record.
- Fields are separated by commas. Fields are returned as strings, exactly as written (no trimming).
- A field may be enclosed in double quotes. Inside a quoted field, commas and line breaks are part of the value, and a doubled quote `""` stands for one `"`. A `\\r\\n` inside a quoted field is kept as-is.
- An empty line in the middle of the text is a record with one empty field: `[""]`.
- Empty input returns `[]`.
- If a quoted field is never closed, raise `ValueError`.
Use only the Python standard library."""

TESTS = [
    (["a,b,c\n1,2,3\n"], [["a", "b", "c"], ["1", "2", "3"]]),
    (['x,"hello, world",y'], [["x", "hello, world", "y"]]),
    (['"multi\nline",2\r\n3,4'], [["multi\nline", "2"], ["3", "4"]]),
    (['"she said ""hi""",,end'], [['she said "hi"', "", "end"]]),
    (["a\n\nb"], [["a"], [""], ["b"]]),
    ([""], []),
    ([',\n'], [["", ""]]),
    (['" keep spaces ",x'], [[" keep spaces ", "x"]]),
    (['"a\r\nb"'], [["a\r\nb"]]),
    (['"open,never closed'], "ValueError"),
]
TEST_CALL = "args"

REFERENCE_CODE = '''
def parse_csv(text):
    if text == "":
        return []
    rows, row, field = [], [], []
    i, n, inq = 0, len(text), False
    while i < n:
        c = text[i]
        if inq:
            if c == '"':
                if i + 1 < n and text[i + 1] == '"':
                    field.append('"'); i += 2; continue
                inq = False; i += 1; continue
            field.append(c); i += 1; continue
        if c == '"':
            inq = True; i += 1; continue
        if c == ',':
            row.append("".join(field)); field = []; i += 1; continue
        if c == '\\r' and i + 1 < n and text[i + 1] == '\\n':
            row.append("".join(field)); rows.append(row); row, field = [], []; i += 2; continue
        if c == '\\n':
            row.append("".join(field)); rows.append(row); row, field = [], []; i += 1; continue
        field.append(c); i += 1
    if inq:
        raise ValueError("unclosed quote")
    if field or row:
        row.append("".join(field)); rows.append(row)
    return rows
'''
