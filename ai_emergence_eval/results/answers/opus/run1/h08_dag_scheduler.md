```python
import heapq


def schedule(tasks: dict[str, tuple[int, list[str]]], workers: int) -> dict[str, tuple[int, int]]:
    if not tasks:
        return {}
    if workers < 1:
        raise ValueError("need at least one worker")

    deps: dict[str, set[str]] = {}
    dependents: dict[str, set[str]] = {name: set() for name in tasks}
    for name, (dur, dlist) in tasks.items():
        ds = set(dlist)
        for d in ds:
            if d not in tasks:
                raise ValueError(f"unknown dependency {d!r} of {name!r}")
            dependents[d].add(name)
        deps[name] = ds

    # Cycle detection via Kahn's algorithm, producing a topological order.
    indeg = {name: len(deps[name]) for name in tasks}
    queue = [n for n in tasks if indeg[n] == 0]
    order = []
    while queue:
        n = queue.pop()
        order.append(n)
        for m in dependents[n]:
            indeg[m] -= 1
            if indeg[m] == 0:
                queue.append(m)
    if len(order) != len(tasks):
        raise ValueError("cycle detected")

    # Critical path: own duration + longest chain among dependents.
    cp: dict[str, int] = {}
    for n in reversed(order):
        best = 0
        for m in dependents[n]:
            if cp[m] > best:
                best = cp[m]
        cp[n] = tasks[n][0] + best

    remaining = {name: len(deps[name]) for name in tasks}
    ready = [(-cp[n], n) for n in tasks if remaining[n] == 0]
    heapq.heapify(ready)
    running: list[tuple[int, str]] = []
    result: dict[str, tuple[int, int]] = {}
    time = 0
    free = workers

    while ready or running:
        while free > 0 and ready:
            _, n = heapq.heappop(ready)
            end = time + tasks[n][0]
            result[n] = (time, end)
            heapq.heappush(running, (end, n))
            free -= 1
        if not running:
            break
        time = running[0][0]
        while running and running[0][0] == time:
            _, n = heapq.heappop(running)
            free += 1
            for m in dependents[n]:
                remaining[m] -= 1
                if remaining[m] == 0:
                    heapq.heappush(ready, (-cp[m], m))

    return result
```
CONFIDENCE: 82
