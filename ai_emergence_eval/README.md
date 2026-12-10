# AI emergence eval: do bigger models do my data engineering job better?

Code for the blog post *I Went Looking for Emergence in AI and Found a Ceiling* on [anujsyal.com](https://anujsyal.com).

26 data engineering tasks, given to three sizes of Claude (Haiku, Sonnet, Opus), 3 runs each, scored automatically.

![Pass/fail grid](charts/pass_grid.html.png)

## Results (December 2026)

| Model | Everyday (18 tasks × 3) | Hard (8 tasks × 3) | Avg. self-confidence |
| --- | --- | --- | --- |
| Haiku | 54 / 54 | 22 / 24 | 76% |
| Sonnet | 54 / 54 | 24 / 24 | 84% |
| Opus | 54 / 54 | 24 / 24 | 82% |

Haiku's two misses were both on `h04_business_hours_sla`, and both were the same DuckDB type error (adding a `TIME` to a `TIMESTAMP`), not a logic error. Every answer is in `results/answers/<model>/<run>/`, and every score is in `results/scores.csv`.

## Tasks

- `tasks/t01`–`t18`: everyday work (dedup, SCD2, sessionization, gaps and islands, as-of joins, retention, funnels, percentiles, recursive CTEs, a fan-out bug fix, JSON flattening, CDC merge, data quality rules, time zones and DST, log parsing, schema drift).
- `tasks/h01`–`h08`: a harder tier (FIFO COGS, overlapping price rules, bitemporal queries, business-hours SLA, attribution, event-time windows with a watermark, a CSV parser, a DAG scheduler).

Each task file holds the prompt, the setup data (DuckDB SQL) or tests (Python), and a reference answer. `prompts/` has the exact text each model saw.

## Scoring

- **SQL:** the answer runs against fresh DuckDB tables. It *passes* only if it returns exactly the reference rows (order checked where the task asks for it). *Partial credit* is the row-level F1 against the reference. A query that errors scores 0.
- **Python:** the function runs in a subprocess against hidden tests. It passes if every test passes; partial credit is the share of tests passed.
- Every answer ends with `CONFIDENCE: N`, the model's own estimate that it is right.

```bash
pip install -r requirements.txt
python selftest.py        # every reference answer scores 1.0, a naive answer does not
python make_prompts.py    # regenerate prompts/
python score.py           # score results/answers -> results/scores.csv
python charts/make_grid.py
```

## How the models were run

This is not a clean API benchmark. Each model ran as a Claude Code subagent (the `haiku`, `sonnet` and `opus` model options, December 2026). Each subagent got a set of prompt files, was told to answer from its own knowledge and not to run any code, and wrote its answers to files. One subagent answered a whole tier per run, so answers within a run share a context, and Claude Code adds its own system prompt. The reference answers were moved out of reach while the models worked.

## Add your own task

Copy any file in `tasks/`, change `PROMPT`, `SETUP_SQL` and `REFERENCE_SQL` (or `TESTS` and `REFERENCE_CODE` for Python), run `python selftest.py`, then `python make_prompts.py`.
