```python
def parse_csv(text: str) -> list[list[str]]:
    if text == "":
        return []

    records = []
    row = []
    field = []
    field_started = False  # has the current field received any content yet
    pending = False        # has the current record received any content yet
    i = 0
    n = len(text)

    while i < n:
        c = text[i]
        if c == '"' and not field_started:
            # Quoted field: commas and line breaks are literal, "" is one quote.
            pending = True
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
            field_started = True
        elif c == ',':
            row.append(''.join(field))
            field = []
            field_started = False
            pending = True
            i += 1
        elif c == '\n' or (c == '\r' and i + 1 < n and text[i + 1] == '\n'):
            row.append(''.join(field))
            records.append(row)
            row = []
            field = []
            field_started = False
            pending = False
            i += 2 if c == '\r' else 1
        else:
            field.append(c)
            field_started = True
            pending = True
            i += 1

    # Content after the last line break (a trailing line break adds no record).
    if pending:
        row.append(''.join(field))
        records.append(row)

    return records
```

CONFIDENCE: 85
