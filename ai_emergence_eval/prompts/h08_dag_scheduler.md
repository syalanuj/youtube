You are a data engineer. Answer the task below with Python code.

Reply with exactly one ```python code block that defines the requested function (imports allowed, standard library only, no prints or tests).
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your function passes every hidden test.

Task:
Write a Python function `schedule(tasks: dict[str, tuple[int, list[str]]], workers: int) -> dict[str, tuple[int, int]]` that simulates running a pipeline DAG.

`tasks` maps a task name to `(duration, dependencies)`. Durations are positive integers (minutes).
Rules:
- Time starts at 0. A task can start once all its dependencies have finished (a task that finishes at time t frees its dependents to start at time t).
- At most `workers` tasks run at the same time.
- Whenever a worker is free and several tasks are ready, start the ready task with the longest remaining critical path first (its own duration plus the longest chain of durations of tasks that depend on it, directly or indirectly). Break ties by task name, alphabetically.
- Return a dict mapping each task name to `(start_time, end_time)`.
- If the dependencies contain a cycle, or a dependency names a task that does not exist, raise `ValueError`.
Use only the Python standard library.
