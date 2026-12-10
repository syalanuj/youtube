```python
def schedule(tasks, workers):
    if workers < 1:
        raise ValueError("workers must be at least 1")

    for name, (duration, deps) in tasks.items():
        for dep in deps:
            if dep not in tasks:
                raise ValueError(f"unknown dependency {dep!r} for task {name!r}")

    dependents = {name: [] for name in tasks}
    remaining = {name: 0 for name in tasks}
    for name, (duration, deps) in tasks.items():
        unique_deps = set(deps)
        remaining[name] = len(unique_deps)
        for dep in unique_deps:
            dependents[dep].append(name)

    # Topological order (Kahn) to detect cycles and to compute critical paths.
    indeg = dict(remaining)
    queue = [name for name in tasks if indeg[name] == 0]
    topo = []
    while queue:
        node = queue.pop()
        topo.append(node)
        for nxt in dependents[node]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                queue.append(nxt)
    if len(topo) != len(tasks):
        raise ValueError("dependency cycle detected")

    # Critical path: own duration plus longest chain of dependents.
    critical = {}
    for name in reversed(topo):
        tail = max((critical[m] for m in dependents[name]), default=0)
        critical[name] = tasks[name][0] + tail

    result = {}
    ready = [name for name in tasks if remaining[name] == 0]
    running = []  # list of (end_time, name)
    t = 0
    while ready or running:
        # Finish every task that completes at the current time.
        finished = [name for end, name in running if end == t]
        running = [(end, name) for end, name in running if end != t]
        for name in finished:
            for nxt in dependents[name]:
                remaining[nxt] -= 1
                if remaining[nxt] == 0:
                    ready.append(nxt)

        # Start as many ready tasks as there are free workers.
        ready.sort(key=lambda n: (-critical[n], n))
        while ready and len(running) < workers:
            name = ready.pop(0)
            duration = tasks[name][0]
            result[name] = (t, t + duration)
            running.append((t + duration, name))

        if running:
            t = min(end for end, _ in running)

    return result
```

CONFIDENCE: 75
