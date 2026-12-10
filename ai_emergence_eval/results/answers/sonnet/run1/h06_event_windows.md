```python
def window_counts(events, window, lateness):
    out = []
    open_windows = {}  # start -> {key: count}
    max_seen = None
    wm = None  # None means below everything

    def close_ready():
        if wm is None:
            return
        ready = sorted(s for s in open_windows if s + window <= wm)
        for s in ready:
            counts = open_windows.pop(s)
            for k in sorted(counts):
                out.append((s, k, counts[k]))

    for t, key in events:
        start = t - t % window
        if wm is not None and start + window <= wm:
            continue
        open_windows.setdefault(start, {})
        open_windows[start][key] = open_windows[start].get(key, 0) + 1
        if max_seen is None or t > max_seen:
            max_seen = t
        wm = max_seen - lateness
        close_ready()

    for s in sorted(open_windows):
        counts = open_windows[s]
        for k in sorted(counts):
            out.append((s, k, counts[k]))
    return out
```
CONFIDENCE: 90
