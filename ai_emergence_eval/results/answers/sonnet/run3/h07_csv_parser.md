```python
def parse_csv(text):
    records = []
    row = []
    field = []
    pending = False
    i = 0
    n = len(text)
    while i < n:
        c = text[i]
        if c == '"' and not field and not _started(row, field, pending, i, text):
            pass
        if c == '"' and not field and (i == 0 or text[i - 1] in ',\n'):
            # quoted field start
            pending = True
            i += 1
            closed = False
            while i < n:
                ch = text[i]
                if ch == '"':
                    if i + 1 < n and text[i + 1] == '"':
                        field.append('"')
                        i += 2
                        continue
                    i += 1
                    closed = True
                    break
                field.append(ch)
                i += 1
            if not closed:
                raise ValueError("unterminated quoted field")
            continue
        if c == ',':
            row.append(''.join(field))
            field = []
            pending = True
            i += 1
        elif c == '\n':
            row.append(''.join(field))
            records.append(row)
            row = []
            field = []
            pending = False
            i += 1
        elif c == '\r' and i + 1 < n and text[i + 1] == '\n':
            row.append(''.join(field))
            records.append(row)
            row = []
            field = []
            pending = False
            i += 2
        else:
            field.append(c)
            pending = True
            i += 1
    if pending:
        row.append(''.join(field))
        records.append(row)
    return records


def _started(row, field, pending, i, text):
    return False
```
CONFIDENCE: 85
