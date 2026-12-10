```python
def window_counts(events, window, lateness):
    open_windows = {}
    out = []
    wm = None
    max_t = None

    def close_upto(limit):
        starts = sorted(s for s in open_windows if s + window <= limit)
        for s in starts:
            counts = open_windows.pop(s)
            for k in sorted(counts):
                out.append((s, k, counts[k]))

    for t, key in events:
        start = t - t % window
        if wm is not None and start + window <= wm:
            continue
        d = open_windows.setdefault(start, {})
        d[key] = d.get(key, 0) + 1
        if max_t is None or t > max_t:
            max_t = t
        wm = max_t - lateness
        close_upto(wm)

    for s in sorted(open_windows):
        counts = open_windows[s]
        for k in sorted(counts):
            out.append((s, k, counts[k]))
    open_windows.clear()
    return out
```
CONFIDENCE: 90
