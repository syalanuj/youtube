```python
def parse_csv(text):
    records = []
    row = []
    field = []
    started = False
    fstart = True
    i = 0
    n = len(text)
    while i < n:
        c = text[i]
        if c == '"' and fstart:
            i += 1
            closed = False
            while i < n:
                ch = text[i]
                if ch == '"':
                    if i + 1 < n and text[i + 1] == '"':
                        field.append('"')
                        i += 2
                        continue
                    closed = True
                    i += 1
                    break
                field.append(ch)
                i += 1
            if not closed:
                raise ValueError("unterminated quoted field")
            started = True
            fstart = False
            continue
        if c == ',':
            row.append(''.join(field))
            field = []
            started = True
            fstart = True
            i += 1
        elif c == '\n' or (c == '\r' and i + 1 < n and text[i + 1] == '\n'):
            row.append(''.join(field))
            records.append(row)
            row = []
            field = []
            started = False
            fstart = True
            i += 1 if c == '\n' else 2
        else:
            field.append(c)
            started = True
            fstart = False
            i += 1
    if started:
        row.append(''.join(field))
        records.append(row)
    return records
```
CONFIDENCE: 85
