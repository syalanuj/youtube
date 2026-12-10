```python
def parse_csv(text: str) -> list[list[str]]:
    rows: list[list[str]] = []
    row: list[str] = []
    field: list[str] = []
    field_start = True
    pending = False
    i = 0
    n = len(text)
    while i < n:
        c = text[i]
        if c == '"' and field_start:
            i += 1
            closed = False
            while i < n:
                ch = text[i]
                if ch == '"':
                    if i + 1 < n and text[i + 1] == '"':
                        field.append('"')
                        i += 2
                    else:
                        i += 1
                        closed = True
                        break
                else:
                    field.append(ch)
                    i += 1
            if not closed:
                raise ValueError("unclosed quoted field")
            field_start = False
            pending = True
            continue
        if c == ',':
            row.append(''.join(field))
            field = []
            field_start = True
            pending = True
            i += 1
            continue
        if c == '\n' or (c == '\r' and i + 1 < n and text[i + 1] == '\n'):
            row.append(''.join(field))
            rows.append(row)
            row = []
            field = []
            field_start = True
            pending = False
            i += 1 if c == '\n' else 2
            continue
        field.append(c)
        field_start = False
        pending = True
        i += 1
    if pending:
        row.append(''.join(field))
        rows.append(row)
    return rows
```
CONFIDENCE: 82
