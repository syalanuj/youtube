```python
def parse_csv(text):
    records = []
    record = []
    field = []
    pending = False  # any content consumed in the current record
    i = 0
    n = len(text)
    while i < n:
        c = text[i]
        if c == '"' and not field and (not pending or (record and True)) and _at_field_start(text, i, field):
            # quoted field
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
                    closed = True
                    i += 1
                    break
                field.append(ch)
                i += 1
            if not closed:
                raise ValueError("unterminated quoted field")
            # lenient: any characters after closing quote until delimiter are appended
            while i < n and text[i] not in ',\n' and not (text[i] == '\r' and i + 1 < n and text[i + 1] == '\n'):
                field.append(text[i])
                i += 1
            continue
        if c == ',':
            record.append(''.join(field))
            field = []
            pending = True
            i += 1
        elif c == '\n':
            record.append(''.join(field))
            records.append(record)
            record = []
            field = []
            pending = False
            i += 1
        elif c == '\r' and i + 1 < n and text[i + 1] == '\n':
            record.append(''.join(field))
            records.append(record)
            record = []
            field = []
            pending = False
            i += 2
        else:
            field.append(c)
            pending = True
            i += 1
    if pending:
        record.append(''.join(field))
        records.append(record)
    return records


def _at_field_start(text, i, field):
    # A quote opens a quoted field only at the start of a field.
    if field:
        return False
    if i == 0:
        return True
    return text[i - 1] in ',\n'
```
CONFIDENCE: 82
