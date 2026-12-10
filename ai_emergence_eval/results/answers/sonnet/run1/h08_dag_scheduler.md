```python
import heapq


def schedule(tasks, workers):
    names = list(tasks)
    deps = {}
    for name, (dur, d) in tasks.items():
        ds = set(d)
        for x in ds:
            if x not in tasks:
                raise ValueError("unknown dependency: %r" % (x,))
        deps[name] = ds

    children = {n: [] for n in names}
    for n in names:
        for x in deps[n]:
            children[x].append(n)

    # cycle detection (Kahn) and topological order
    indeg = {n: len(deps[n]) for n in names}
    stack = [n for n in names if indeg[n] == 0]
    topo = []
    while stack:
        u = stack.pop()
        topo.append(u)
        for v in children[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                stack.append(v)
    if len(topo) != len(names):
        raise ValueError("cycle detected")

    cp = {}
    for u in reversed(topo):
        best = 0
        for v in children[u]:
            if cp[v] > best:
                best = cp[v]
        cp[u] = tasks[u][0] + best

    result = {}
    done = set()
    started = set()
    running = []  # heap of (end, name)
    time = 0
    total = len(names)
    while len(done) < total:
        while running and running[0][0] <= time:
            _, nm = heapq.heappop(running)
            done.add(nm)
        ready = [n for n in names
                 if n not in started and all(d in done for d in deps[n])]
        ready.sort(key=lambda n: (-cp[n], n))
        for n in ready:
            if len(running) >= workers:
                break
            end = time + tasks[n][0]
            result[n] = (time, end)
            started.add(n)
            heapq.heappush(running, (end, n))
        if len(done) >= total:
            break
        if not running:
            break
        time = running[0][0]
    return result
```
CONFIDENCE: 88
