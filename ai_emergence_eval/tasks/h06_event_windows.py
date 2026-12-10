KIND = "python"
TITLE = "Event-time windows with a watermark and late data"
CATEGORY = "hard-streaming"
FUNCTION = "window_counts"

PROMPT = """Write a Python function `window_counts(events: list[tuple[int, str]], window: int, lateness: int) -> list[tuple[int, str, int]]` that simulates a streaming aggregation.

`events` arrive in the given list order; each is `(event_time, key)` with event_time in seconds.
Rules:
- Tumbling windows of `window` seconds by event time: an event belongs to the window starting at `event_time - event_time % window`.
- The watermark is the maximum event_time seen so far (including the current event) minus `lateness`. It starts below every event time.
- A window `[start, start + window)` closes once the watermark reaches `start + window` or more. When it closes, emit one `(window_start, key, count)` tuple per key that had events in it.
- An event is late if the end of its window (`start + window`) is less than or equal to the watermark as it stood before this event. Late events are dropped (not counted anywhere), even if their window never had any events.
- Process each event in this order: first check whether it is late and drop it if so; otherwise add it; then advance the watermark and close any windows it allows.
- At the end of the input, close all remaining open windows.
- Return emitted tuples in emission order. When several windows close at once, emit them by window_start ascending, and within a window by key ascending.
Use only the Python standard library."""

TESTS = [
    ([[(1, "a"), (2, "b"), (11, "a"), (3, "a"), (25, "b"), (12, "a"), (4, "b")], 10, 5],
     [(0, "a", 2), (0, "b", 1), (10, "a", 1), (20, "b", 1)]),
    ([[], 10, 0], []),
    ([[(5, "x"), (10, "x"), (9, "x")], 10, 0], [(0, "x", 1), (10, "x", 1)]),
    ([[(0, "k"), (30, "k"), (29, "k"), (19, "k")], 10, 10], [(0, "k", 1), (20, "k", 1), (30, "k", 1)]),
    ([[(7, "b"), (7, "a"), (100, "z")], 5, 0], [(5, "a", 1), (5, "b", 1), (100, "z", 1)]),
]
TEST_CALL = "args"

REFERENCE_CODE = '''
def window_counts(events, window, lateness):
    open_w = {}
    closed = set()
    out = []
    wm = None
    for t, k in events:
        start = t - t % window
        if wm is not None and start + window <= wm:
            continue
        open_w.setdefault(start, {}).setdefault(k, 0)
        open_w[start][k] += 1
        m = t - lateness
        wm = m if wm is None else max(wm, m)
        for s in sorted(open_w):
            if wm >= s + window:
                for key in sorted(open_w[s]):
                    out.append((s, key, open_w[s][key]))
                closed.add(s)
                del open_w[s]
    for s in sorted(open_w):
        for key in sorted(open_w[s]):
            out.append((s, key, open_w[s][key]))
    return out
'''
