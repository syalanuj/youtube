You are a data engineer. Answer the task below with Python code.

Reply with exactly one ```python code block that defines the requested function (imports allowed, standard library only, no prints or tests).
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your function passes every hidden test.

Task:
Write a Python function `window_counts(events: list[tuple[int, str]], window: int, lateness: int) -> list[tuple[int, str, int]]` that simulates a streaming aggregation.

`events` arrive in the given list order; each is `(event_time, key)` with event_time in seconds.
Rules:
- Tumbling windows of `window` seconds by event time: an event belongs to the window starting at `event_time - event_time % window`.
- The watermark is the maximum event_time seen so far (including the current event) minus `lateness`. It starts below every event time.
- A window `[start, start + window)` closes once the watermark reaches `start + window` or more. When it closes, emit one `(window_start, key, count)` tuple per key that had events in it.
- An event is late if the end of its window (`start + window`) is less than or equal to the watermark as it stood before this event. Late events are dropped (not counted anywhere), even if their window never had any events.
- Process each event in this order: first check whether it is late and drop it if so; otherwise add it; then advance the watermark and close any windows it allows.
- At the end of the input, close all remaining open windows.
- Return emitted tuples in emission order. When several windows close at once, emit them by window_start ascending, and within a window by key ascending.
Use only the Python standard library.
