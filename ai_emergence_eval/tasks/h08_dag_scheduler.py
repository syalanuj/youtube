KIND = "python"
TITLE = "Schedule a pipeline DAG on limited workers"
CATEGORY = "hard-orchestration"
FUNCTION = "schedule"

PROMPT = """Write a Python function `schedule(tasks: dict[str, tuple[int, list[str]]], workers: int) -> dict[str, tuple[int, int]]` that simulates running a pipeline DAG.

`tasks` maps a task name to `(duration, dependencies)`. Durations are positive integers (minutes).
Rules:
- Time starts at 0. A task can start once all its dependencies have finished (a task that finishes at time t frees its dependents to start at time t).
- At most `workers` tasks run at the same time.
- Whenever a worker is free and several tasks are ready, start the ready task with the longest remaining critical path first (its own duration plus the longest chain of durations of tasks that depend on it, directly or indirectly). Break ties by task name, alphabetically.
- Return a dict mapping each task name to `(start_time, end_time)`.
- If the dependencies contain a cycle, or a dependency names a task that does not exist, raise `ValueError`.
Use only the Python standard library."""

TESTS = [
    ([{"a": (3, []), "b": (2, ["a"]), "c": (1, [])}, 1],
     {"a": (0, 3), "b": (3, 5), "c": (5, 6)}),
    ([{"a": (3, []), "b": (2, ["a"]), "c": (1, [])}, 2],
     {"a": (0, 3), "c": (0, 1), "b": (3, 5)}),
    ([{"x": (2, []), "y": (2, []), "z": (5, ["x"]), "w": (1, ["y"])}, 1],
     {"x": (0, 2), "z": (2, 7), "y": (7, 9), "w": (9, 10)}),
    ([{"x": (2, []), "y": (2, []), "z": (5, ["x"]), "w": (1, ["y"])}, 2],
     {"x": (0, 2), "y": (0, 2), "z": (2, 7), "w": (2, 3)}),
    ([{"b": (1, []), "a": (1, [])}, 1], {"a": (0, 1), "b": (1, 2)}),
    ([{"a": (1, ["b"]), "b": (1, ["a"])}, 2], "ValueError"),
    ([{"a": (1, ["missing"])}, 1], "ValueError"),
    ([{"e": (4, []), "f": (1, []), "g": (1, ["f"]), "h": (1, ["g"]), "i": (1, ["h"])}, 1],
     {"e": (0, 4), "f": (4, 5), "g": (5, 6), "h": (6, 7), "i": (7, 8)}),
]
TEST_CALL = "args"

REFERENCE_CODE = '''
import heapq
def schedule(tasks, workers):
    for t, (_, deps) in tasks.items():
        for d in deps:
            if d not in tasks:
                raise ValueError("missing dep")
    children = {t: [] for t in tasks}
    for t, (_, deps) in tasks.items():
        for d in deps:
            children[d].append(t)
    memo, state = {}, {}
    def cp(t):
        if state.get(t) == 1:
            raise ValueError("cycle")
        if t in memo:
            return memo[t]
        state[t] = 1
        v = tasks[t][0] + max((cp(c) for c in children[t]), default=0)
        state[t] = 2
        memo[t] = v
        return v
    for t in tasks:
        cp(t)
    remaining = {t: len(set(tasks[t][1])) for t in tasks}
    ready = [(-memo[t], t) for t in tasks if remaining[t] == 0]
    heapq.heapify(ready)
    running, out, now = [], {}, 0
    while ready or running:
        while ready and len(running) < workers:
            _, t = heapq.heappop(ready)
            out[t] = (now, now + tasks[t][0])
            heapq.heappush(running, (now + tasks[t][0], t))
        if not running:
            break
        now = running[0][0]
        while running and running[0][0] == now:
            _, t = heapq.heappop(running)
            for c in children[t]:
                remaining[c] -= 1
                if remaining[c] == 0:
                    heapq.heappush(ready, (-memo[c], c))
    if len(out) != len(tasks):
        raise ValueError("cycle")
    return out
'''
