```python
def window_counts(events, window, lateness):
    open_windows = {}  # window_start -> {key: count}
    emitted = []
    max_seen = None
    watermark = None  # None stands for "below every event time"

    def close_ready(limit):
        for start in sorted(s for s in open_windows if s + window <= limit):
            counts = open_windows.pop(start)
            for key in sorted(counts):
                emitted.append((start, key, counts[key]))

    for event_time, key in events:
        start = event_time - event_time % window
        end = start + window
        is_late = watermark is not None and end <= watermark
        if not is_late:
            bucket = open_windows.setdefault(start, {})
            bucket[key] = bucket.get(key, 0) + 1
        max_seen = event_time if max_seen is None else max(max_seen, event_time)
        watermark = max_seen - lateness
        close_ready(watermark)

    close_ready(float("inf"))
    return emitted
```

CONFIDENCE: 80
