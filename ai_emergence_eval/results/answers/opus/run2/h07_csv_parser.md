```python
def parse_csv(text):
    if text == "":
        return []
    records = []
    record = []
    field = []
    i = 0
    n = len(text)
    in_quotes = False
    was_quoted = False      # current field started with a quote
    after_close = False     # just saw the closing quote of a quoted field

    def end_field():
        nonlocal field, was_quoted, after_close
        record.append("".join(field))
        field = []
        was_quoted = False
        after_close = False

    def end_record():
        nonlocal record
        end_field()
        records.append(record)
        record = []

    while i < n:
        c = text[i]
        if in_quotes:
            if c == '"':
                if i + 1 < n and text[i + 1] == '"':
                    field.append('"')
                    i += 2
                    continue
                in_quotes = False
                after_close = True
                i += 1
                continue
            field.append(c)
            i += 1
            continue
        # not in quotes
        if c == ',':
            end_field()
            i += 1
            continue
        if c == '\n':
            end_record()
            i += 1
            continue
        if c == '\r' and i + 1 < n and text[i + 1] == '\n':
            end_record()
            i += 2
            continue
        if after_close:
            raise ValueError("unexpected character after closing quote at position %d" % i)
        if c == '"' and not field and not was_quoted:
            in_quotes = True
            was_quoted = True
            i += 1
            continue
        field.append(c)
        i += 1

    if in_quotes:
        raise ValueError("unterminated quoted field")

    # Text not ending with a line break: flush the last record.
    last = text[-1]
    if not (last == '\n'):
        end_record()
    return records
```
CONFIDENCE: 80
