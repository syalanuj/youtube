```python
def window_counts(events, window, lateness):
    open_windows = {}  # window_start -> {key: count}
    emitted = []
    max_seen = None

    def close_ready(watermark):
        for start in sorted(s for s in open_windows if s + window <= watermark):
            counts = open_windows.pop(start)
            for key in sorted(counts):
                emitted.append((start, key, counts[key]))

    for event_time, key in events:
        start = event_time - event_time % window
        end = start + window
        # Watermark as it stood before this event (None means below every event time).
        if max_seen is not None and end <= max_seen - lateness:
            continue  # late: dropped
        bucket = open_windows.setdefault(start, {})
        bucket[key] = bucket.get(key, 0) + 1
        if max_seen is None or event_time > max_seen:
            max_seen = event_time
        close_ready(max_seen - lateness)

    close_ready(float("inf"))
    return emitted
```

CONFIDENCE: 88
