```python
def window_counts(events, window, lateness):
    open_windows = {}  # start -> {key: count}
    max_seen = None
    watermark = float("-inf")
    out = []

    def close_ready(wm):
        ready = sorted(s for s in open_windows if s + window <= wm)
        for s in ready:
            counts = open_windows.pop(s)
            for k in sorted(counts):
                out.append((s, k, counts[k]))

    for event_time, key in events:
        start = event_time - event_time % window
        end = start + window
        if end <= watermark:
            # late: dropped; it cannot advance the watermark anyway
            continue
        bucket = open_windows.setdefault(start, {})
        bucket[key] = bucket.get(key, 0) + 1
        if max_seen is None or event_time > max_seen:
            max_seen = event_time
        new_wm = max_seen - lateness
        if new_wm > watermark:
            watermark = new_wm
        close_ready(watermark)

    for s in sorted(open_windows):
        counts = open_windows[s]
        for k in sorted(counts):
            out.append((s, k, counts[k]))
    open_windows.clear()
    return out
```
CONFIDENCE: 85
