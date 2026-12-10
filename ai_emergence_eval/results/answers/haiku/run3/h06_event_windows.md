```python
def window_counts(events, window, lateness):
    open_windows = {}  # window_start -> {key: count}
    emitted = []
    max_seen = None
    watermark = None  # None means below every event time

    def close_ready(wm):
        ready = sorted(s for s in open_windows if s + window <= wm)
        for s in ready:
            counts = open_windows.pop(s)
            for k in sorted(counts):
                emitted.append((s, k, counts[k]))

    for event_time, key in events:
        start = event_time - event_time % window
        end = start + window

        # Late check uses the watermark as it stood before this event.
        if watermark is not None and end <= watermark:
            continue

        bucket = open_windows.setdefault(start, {})
        bucket[key] = bucket.get(key, 0) + 1

        if max_seen is None or event_time > max_seen:
            max_seen = event_time
        watermark = max_seen - lateness
        close_ready(watermark)

    # End of input: close all remaining open windows.
    for s in sorted(open_windows):
        counts = open_windows[s]
        for k in sorted(counts):
            emitted.append((s, k, counts[k]))
    open_windows.clear()

    return emitted
```

CONFIDENCE: 80
