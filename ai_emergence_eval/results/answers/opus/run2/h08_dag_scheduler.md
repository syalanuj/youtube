```python
import heapq


def schedule(tasks, workers):
    deps = {}
    for name, (duration, dlist) in tasks.items():
        ds = set(dlist)
        for d in ds:
            if d not in tasks:
                raise ValueError("unknown dependency %r of task %r" % (d, name))
        deps[name] = ds

    dependents = {name: [] for name in tasks}
    for name, ds in deps.items():
        for d in ds:
            dependents[d].append(name)

    # Topological order (Kahn) and cycle detection
    indeg = {name: len(deps[name]) for name in tasks}
    queue = sorted(n for n in tasks if indeg[n] == 0)
    order = []
    tmp_indeg = dict(indeg)
    idx = 0
    while idx < len(queue):
        n = queue[idx]
        idx += 1
        order.append(n)
        for m in dependents[n]:
            tmp_indeg[m] -= 1
            if tmp_indeg[m] == 0:
                queue.append(m)
    if len(order) != len(tasks):
        raise ValueError("dependency cycle detected")

    if not tasks:
        return {}
    if workers < 1:
        raise ValueError("workers must be at least 1")

    # Critical path lengths (own duration + longest chain of dependents)
    cp = {}
    for n in reversed(order):
        best = 0
        for m in dependents[n]:
            if cp[m] > best:
                best = cp[m]
        cp[n] = tasks[n][0] + best

    remaining = dict(indeg)
    ready = []
    for n in tasks:
        if remaining[n] == 0:
            heapq.heappush(ready, (-cp[n], n))

    running = []  # heap of (end_time, name)
    result = {}
    t = 0
    free = workers

    while len(result) < len(tasks) or running:
        # start as many ready tasks as possible at time t
        while free > 0 and ready:
            _, n = heapq.heappop(ready)
            end = t + tasks[n][0]
            result[n] = (t, end)
            heapq.heappush(running, (end, n))
            free -= 1
        if not running:
            break
        # advance to next completion time and finish everything ending then
        t = running[0][0]
        while running and running[0][0] == t:
            _, n = heapq.heappop(running)
            free += 1
            for m in dependents[n]:
                remaining[m] -= 1
                if remaining[m] == 0:
                    heapq.heappush(ready, (-cp[m], m))

    return result
```
CONFIDENCE: 85
