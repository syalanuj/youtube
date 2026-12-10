```python
def schedule(tasks, workers):
    names = list(tasks)
    for name in names:
        for d in tasks[name][1]:
            if d not in tasks:
                raise ValueError("unknown dependency")
    deps = {n: set(tasks[n][1]) for n in names}
    children = {n: [] for n in names}
    for n in names:
        for d in deps[n]:
            children[d].append(n)
    # cycle detection (Kahn)
    indeg = {n: len(deps[n]) for n in names}
    stack = [n for n in names if indeg[n] == 0]
    order = []
    while stack:
        x = stack.pop()
        order.append(x)
        for c in children[x]:
            indeg[c] -= 1
            if indeg[c] == 0:
                stack.append(c)
    if len(order) != len(names):
        raise ValueError("cycle")
    if not names:
        return {}
    if workers < 1:
        raise ValueError("no workers")
    cp = {}
    for x in reversed(order):
        best = 0
        for c in children[x]:
            if cp[c] > best:
                best = cp[c]
        cp[x] = tasks[x][0] + best

    result = {}
    finished = set()
    running = []  # list of (end, name)
    unstarted = set(names)
    t = 0
    while unstarted or running:
        still = []
        for end, nm in running:
            if end <= t:
                finished.add(nm)
            else:
                still.append((end, nm))
        running = still
        if len(running) < workers:
            ready = [n for n in unstarted if deps[n] <= finished]
            ready.sort(key=lambda n: (-cp[n], n))
            for n in ready:
                if len(running) >= workers:
                    break
                dur = tasks[n][0]
                result[n] = (t, t + dur)
                running.append((t + dur, n))
                unstarted.discard(n)
        if running:
            t = min(end for end, _ in running)
        elif unstarted:
            raise ValueError("deadlock")
    return result
```
CONFIDENCE: 88
