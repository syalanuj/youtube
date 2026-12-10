```python
import heapq


def schedule(tasks, workers):
    for name, (dur, deps) in tasks.items():
        for d in deps:
            if d not in tasks:
                raise ValueError("unknown dependency")

    dependents = {n: [] for n in tasks}
    indeg = {}
    for n, (dur, deps) in tasks.items():
        uniq = set(deps)
        indeg[n] = len(uniq)
        for d in uniq:
            dependents[d].append(n)

    # topological order (cycle detection)
    deg = dict(indeg)
    stack = [n for n in tasks if deg[n] == 0]
    topo = []
    while stack:
        n = stack.pop()
        topo.append(n)
        for m in dependents[n]:
            deg[m] -= 1
            if deg[m] == 0:
                stack.append(m)
    if len(topo) != len(tasks):
        raise ValueError("cycle detected")

    cp = {}
    for n in reversed(topo):
        best = 0
        for m in dependents[n]:
            if cp[m] > best:
                best = cp[m]
        cp[n] = tasks[n][0] + best

    result = {}
    remaining = dict(indeg)
    ready = [(-cp[n], n) for n in tasks if remaining[n] == 0]
    heapq.heapify(ready)
    running = []  # (end, name)
    time = 0
    done = 0
    total = len(tasks)
    while done < total:
        while ready and len(running) < workers:
            _, n = heapq.heappop(ready)
            end = time + tasks[n][0]
            result[n] = (time, end)
            heapq.heappush(running, (end, n))
        if not running:
            raise ValueError("cannot schedule")
        time = running[0][0]
        while running and running[0][0] == time:
            _, n = heapq.heappop(running)
            done += 1
            for m in dependents[n]:
                remaining[m] -= 1
                if remaining[m] == 0:
                    heapq.heappush(ready, (-cp[m], m))
    return result
```
CONFIDENCE: 88
