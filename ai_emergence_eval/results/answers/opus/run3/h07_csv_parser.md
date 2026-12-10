```python
def parse_csv(text):
    if text == "":
        return []
    records = []
    record = []
    field = []
    i = 0
    n = len(text)
    at_record_start = True

    while i < n:
        # start of a field
        at_record_start_field = at_record_start
        at_record_start = False
        if text[i] == '"':
            # quoted field
            i += 1
            closed = False
            while i < n:
                c = text[i]
                if c == '"':
                    if i + 1 < n and text[i + 1] == '"':
                        field.append('"')
                        i += 2
                    else:
                        i += 1
                        closed = True
                        break
                else:
                    field.append(c)
                    i += 1
            if not closed:
                raise ValueError("unterminated quoted field")
            # after closing quote: must be comma, line break, or end
            if i < n:
                c = text[i]
                if c == ',':
                    record.append(''.join(field))
                    field = []
                    i += 1
                    if i >= n:
                        record.append('')
                        records.append(record)
                        record = []
                        return records
                    continue
                elif c == '\n':
                    record.append(''.join(field))
                    field = []
                    records.append(record)
                    record = []
                    i += 1
                    at_record_start = True
                    continue
                elif c == '\r' and i + 1 < n and text[i + 1] == '\n':
                    record.append(''.join(field))
                    field = []
                    records.append(record)
                    record = []
                    i += 2
                    at_record_start = True
                    continue
                else:
                    raise ValueError("unexpected character after closing quote")
            else:
                record.append(''.join(field))
                field = []
                records.append(record)
                record = []
                return records
        else:
            # unquoted field
            while i < n:
                c = text[i]
                if c == ',':
                    break
                if c == '\n':
                    break
                if c == '\r' and i + 1 < n and text[i + 1] == '\n':
                    break
                field.append(c)
                i += 1
            record.append(''.join(field))
            field = []
            if i >= n:
                records.append(record)
                record = []
                return records
            c = text[i]
            if c == ',':
                i += 1
                if i >= n:
                    record.append('')
                    records.append(record)
                    record = []
                    return records
                continue
            elif c == '\n':
                records.append(record)
                record = []
                i += 1
                at_record_start = True
                continue
            else:  # \r\n
                records.append(record)
                record = []
                i += 2
                at_record_start = True
                continue

    # Reached end right after a record terminator: no extra record.
    return records
```
CONFIDENCE: 75
