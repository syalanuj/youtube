```python
import heapq


def schedule(tasks: dict[str, tuple[int, list[str]]], workers: int) -> dict[str, tuple[int, int]]:
    # Validate dependencies exist.
    for name, (_, deps) in tasks.items():
        for d in deps:
            if d not in tasks:
                raise ValueError(f"unknown dependency {d!r} for task {name!r}")

    dependents = {name: [] for name in tasks}
    indeg = {name: 0 for name in tasks}
    for name, (_, deps) in tasks.items():
        for d in set(deps):
            dependents[d].append(name)
            indeg[name] += 1

    # Topological order (Kahn) to detect cycles and to compute critical paths.
    topo = []
    remaining = dict(indeg)
    queue = [name for name in tasks if remaining[name] == 0]
    heapq.heapify(queue)
    while queue:
        nm = heapq.heappop(queue)
        topo.append(nm)
        for c in dependents[nm]:
            remaining[c] -= 1
            if remaining[c] == 0:
                heapq.heappush(queue, c)
    if len(topo) != len(tasks):
        raise ValueError("dependency cycle detected")

    # Critical path: own duration plus longest chain of dependents.
    cp = {}
    for nm in reversed(topo):
        duration = tasks[nm][0]
        cp[nm] = duration + max((cp[c] for c in dependents[nm]), default=0)

    # Event-driven simulation.
    result = {}
    running = {}  # name -> end time
    ready = []    # heap of (-critical_path, name)
    for name in tasks:
        if indeg[name] == 0:
            heapq.heappush(ready, (-cp[name], name))

    t = 0
    while True:
        # Start as many ready tasks as there are free workers at time t.
        while ready and len(running) < workers:
            _, nm = heapq.heappop(ready)
            end = t + tasks[nm][0]
            running[nm] = end
            result[nm] = (t, end)

        if not running:
            break

        # Advance to the next completion time.
        t = min(running.values())
        finished = [nm for nm, e in running.items() if e == t]
        for nm in finished:
            del running[nm]
            for c in dependents[nm]:
                indeg[c] -= 1
                if indeg[c] == 0:
                    heapq.heappush(ready, (-cp[c], c))

    return result
```

CONFIDENCE: 70
