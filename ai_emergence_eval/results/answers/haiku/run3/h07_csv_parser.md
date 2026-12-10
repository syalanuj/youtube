```python
def parse_csv(text: str) -> list[list[str]]:
    if text == "":
        return []

    records = []
    row = []
    field = []
    in_quotes = False
    at_field_start = True
    dirty = False  # True if anything was consumed since the last record ended
    i = 0
    n = len(text)

    while i < n:
        ch = text[i]
        dirty = True

        if in_quotes:
            if ch == '"':
                if i + 1 < n and text[i + 1] == '"':
                    field.append('"')
                    i += 2
                    continue
                in_quotes = False
            else:
                field.append(ch)
            i += 1
            continue

        if ch == '"' and at_field_start:
            in_quotes = True
            at_field_start = False
            i += 1
            continue

        at_field_start = False

        if ch == ',':
            row.append(''.join(field))
            field = []
            at_field_start = True
            i += 1
        elif ch == '\n' or (ch == '\r' and i + 1 < n and text[i + 1] == '\n'):
            row.append(''.join(field))
            records.append(row)
            row = []
            field = []
            at_field_start = True
            dirty = False
            i += 1 if ch == '\n' else 2
        else:
            field.append(ch)
            i += 1

    if in_quotes:
        raise ValueError("unclosed quoted field")

    if dirty:
        row.append(''.join(field))
        records.append(row)

    return records
```

CONFIDENCE: 85
