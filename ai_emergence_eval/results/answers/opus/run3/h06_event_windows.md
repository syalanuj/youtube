```python
def window_counts(events, window, lateness):
    open_windows = {}  # start -> {key: count}
    out = []
    max_seen = None
    watermark = None  # None means below every event time

    for event_time, key in events:
        start = event_time - event_time % window
        end = start + window
        late = watermark is not None and end <= watermark
        if not late:
            bucket = open_windows.setdefault(start, {})
            bucket[key] = bucket.get(key, 0) + 1
        if max_seen is None or event_time > max_seen:
            max_seen = event_time
        new_wm = max_seen - lateness
        if watermark is None or new_wm > watermark:
            watermark = new_wm
        to_close = sorted(s for s in open_windows if s + window <= watermark)
        for s in to_close:
            bucket = open_windows.pop(s)
            for k in sorted(bucket):
                out.append((s, k, bucket[k]))

    for s in sorted(open_windows):
        bucket = open_windows[s]
        for k in sorted(bucket):
            out.append((s, k, bucket[k]))
    return out
```
CONFIDENCE: 85
