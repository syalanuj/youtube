```python
from collections import defaultdict


def window_counts(events: list[tuple[int, str]], window: int, lateness: int) -> list[tuple[int, str, int]]:
    open_windows: dict[int, dict[str, int]] = {}
    max_seen = None
    watermark = None
    out: list[tuple[int, str, int]] = []

    def close_upto(wm):
        to_close = sorted(s for s in open_windows if s + window <= wm)
        for s in to_close:
            counts = open_windows.pop(s)
            for k in sorted(counts):
                out.append((s, k, counts[k]))

    for event_time, key in events:
        start = event_time - event_time % window
        end = start + window
        late = watermark is not None and end <= watermark
        if not late:
            counts = open_windows.setdefault(start, defaultdict(int))
            counts[key] += 1
        if max_seen is None or event_time > max_seen:
            max_seen = event_time
        watermark = max_seen - lateness
        close_upto(watermark)

    for s in sorted(open_windows):
        counts = open_windows[s]
        for k in sorted(counts):
            out.append((s, k, counts[k]))
    open_windows.clear()
    return out
```
CONFIDENCE: 80
