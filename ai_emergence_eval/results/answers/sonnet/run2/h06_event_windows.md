```python
def window_counts(events, window, lateness):
    out = []
    open_w = {}
    max_t = None
    wm = None  # below every event time
    for t, key in events:
        start = t - t % window
        if wm is not None and start + window <= wm:
            continue
        d = open_w.setdefault(start, {})
        d[key] = d.get(key, 0) + 1
        if max_t is None or t > max_t:
            max_t = t
        new_wm = max_t - lateness
        if wm is None or new_wm > wm:
            wm = new_wm
        closing = sorted(s for s in open_w if s + window <= wm)
        for s in closing:
            for k in sorted(open_w[s]):
                out.append((s, k, open_w[s][k]))
            del open_w[s]
    for s in sorted(open_w):
        for k in sorted(open_w[s]):
            out.append((s, k, open_w[s][k]))
    return out
```
CONFIDENCE: 88
