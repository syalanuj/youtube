```python
from collections import deque


def schedule(tasks, workers):
    # Validate dependencies exist.
    for name, (duration, deps) in tasks.items():
        for dep in deps:
            if dep not in tasks:
                raise ValueError(f"unknown dependency {dep!r} for task {name!r}")
    if tasks and workers < 1:
        raise ValueError("workers must be at least 1")

    dependents = {name: [] for name in tasks}
    indeg = {}
    for name, (duration, deps) in tasks.items():
        unique_deps = set(deps)
        indeg[name] = len(unique_deps)
        for dep in unique_deps:
            dependents[dep].append(name)

    # Topological order (Kahn); leftover tasks mean a cycle.
    queue = deque(sorted(n for n in tasks if indeg[n] == 0))
    topo = []
    while queue:
        n = queue.popleft()
        topo.append(n)
        for m in sorted(dependents[n]):
            indeg[m] -= 1
            if indeg[m] == 0:
                queue.append(m)
    if len(topo) != len(tasks):
        raise ValueError("dependency cycle detected")

    # Critical path: own duration plus longest chain of dependents.
    cp = {}
    for n in reversed(topo):
        cp[n] = tasks[n][0] + max((cp[m] for m in dependents[n]), default=0)

    waiting = set(tasks)
    finished = set()
    running = []  # list of (end_time, name)
    result = {}
    now = 0

    while waiting or running:
        ready = [n for n in waiting if all(d in finished for d in tasks[n][1])]
        ready.sort(key=lambda n: (-cp[n], n))
        free = workers - len(running)
        for n in ready[:max(free, 0)]:
            end = now + tasks[n][0]
            result[n] = (now, end)
            running.append((end, n))
            waiting.discard(n)
        if not running:
            break
        now = min(end for end, _ in running)
        for end, n in running:
            if end == now:
                finished.add(n)
        running = [(end, n) for end, n in running if end > now]

    return result
```

CONFIDENCE: 72
