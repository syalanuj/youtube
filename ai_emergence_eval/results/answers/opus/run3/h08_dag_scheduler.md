```python
import heapq


def schedule(tasks, workers):
    names = list(tasks)
    deps = {}
    dependents = {n: [] for n in names}
    for n in names:
        dur, ds = tasks[n]
        ds_set = []
        seen = set()
        for d in ds:
            if d not in tasks:
                raise ValueError("unknown dependency: %r" % (d,))
            if d not in seen:
                seen.add(d)
                ds_set.append(d)
        deps[n] = ds_set
        for d in ds_set:
            dependents[d].append(n)

    # Topological order (Kahn) and cycle detection
    indeg = {n: len(deps[n]) for n in names}
    queue = [n for n in names if indeg[n] == 0]
    order = []
    qi = 0
    while qi < len(queue):
        n = queue[qi]
        qi += 1
        order.append(n)
        for m in dependents[n]:
            indeg[m] -= 1
            if indeg[m] == 0:
                queue.append(m)
    if len(order) != len(names):
        raise ValueError("cycle detected")

    if not names:
        return {}
    if workers < 1:
        raise ValueError("workers must be at least 1")

    # Critical path lengths
    cp = {}
    for n in reversed(order):
        best = 0
        for m in dependents[n]:
            if cp[m] > best:
                best = cp[m]
        cp[n] = tasks[n][0] + best

    remaining = {n: len(deps[n]) for n in names}
    ready = []
    for n in names:
        if remaining[n] == 0:
            heapq.heappush(ready, (-cp[n], n))

    running = []  # (end_time, name)
    result = {}
    t = 0
    free = workers
    done = 0
    total = len(names)

    while done < total:
        # start as many ready tasks as possible at time t
        while free > 0 and ready:
            _, n = heapq.heappop(ready)
            end = t + tasks[n][0]
            result[n] = (t, end)
            heapq.heappush(running, (end, n))
            free -= 1
        if not running:
            # should not happen for a valid DAG
            raise ValueError("unable to schedule")
        # advance to next completion time
        t = running[0][0]
        while running and running[0][0] == t:
            _, n = heapq.heappop(running)
            free += 1
            done += 1
            for m in dependents[n]:
                remaining[m] -= 1
                if remaining[m] == 0:
                    heapq.heappush(ready, (-cp[m], m))

    return result
```
CONFIDENCE: 82
