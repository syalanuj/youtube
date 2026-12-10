```python
def parse_csv(text: str) -> list[list[str]]:
    records = []
    row = []
    field = []
    in_quotes = False
    at_field_start = True
    pending = False  # True when characters of the current record were consumed
    i = 0
    n = len(text)

    def end_record():
        row.append("".join(field))
        records.append(list(row))

    while i < n:
        c = text[i]
        if in_quotes:
            if c == '"':
                if i + 1 < n and text[i + 1] == '"':
                    field.append('"')
                    i += 2
                    continue
                in_quotes = False
                i += 1
                continue
            field.append(c)
            i += 1
            continue

        if c == '"' and at_field_start:
            in_quotes = True
            at_field_start = False
            pending = True
            i += 1
        elif c == ",":
            row.append("".join(field))
            field = []
            at_field_start = True
            pending = True
            i += 1
        elif c == "\r" and i + 1 < n and text[i + 1] == "\n":
            end_record()
            row, field = [], []
            at_field_start = True
            pending = False
            i += 2
        elif c == "\n":
            end_record()
            row, field = [], []
            at_field_start = True
            pending = False
            i += 1
        else:
            field.append(c)
            at_field_start = False
            pending = True
            i += 1

    if in_quotes:
        raise ValueError("unclosed quoted field")

    if pending:
        end_record()

    return records
```

CONFIDENCE: 80
