# Does intelligence emerge with scale? Qwen 0.5B to 14B vs Claude

Code and results for the blog post "Is Intelligence an Emergent Property of LLMs? Testing Qwen 0.5B to 14B" on [anujsyal.com](https://anujsyal.com).

Five sizes of one open model family (Qwen 2.5 Instruct, 4-bit GGUF, run on CPU with llama.cpp) and Claude Opus as a frontier reference answer the same 260 generated in-context tasks. Every Qwen answer is scored two ways:

- **Exact match**: the greedy answer is exactly right (pass/fail).
- **Probability on the correct answer**: the probability the model gives the right answer token by token. This is a smooth metric, so it shows whether a "sudden jump" in exact match is real or a scoring artifact (the "mirage" argument from Schaeffer et al., 2023).

![Accuracy by model size](charts/scaling.png)

## Tasks

All tasks are generated from a fixed seed in `tasks.py`, 20 items per difficulty level.

| Family | What the model must do | Difficulty knob |
| --- | --- | --- |
| `state_tracking` | Replay a CDC-style change log (INSERT / UPDATE / += / DELETE) and give a key's final value | 2, 4, 8, 16 operations |
| `aggregation` | Work out `SELECT SUM(amount)` over a 12-row table by hand | 0 to 3 WHERE conditions (fewer conditions = more numbers to add) |
| `rule_induction` | Learn a hidden product-code transformation from 6 examples and apply it | 1 to 3 chained operations |
| `flipped_labels` | Label records PASS/FAIL following the examples' convention, where the convention may be flipped against common sense | normal (0.0) or flipped (1.0) |

## Results (exact match, %)

| Task | Level | 0.5B | 1.5B | 3B | 7B | 14B | Claude |
| --- | --- | --- | --- | --- | --- | --- | --- |
| state_tracking | 2 | 70 | 85 | 100 | 100 | 100 | 100 |
| state_tracking | 4 | 30 | 60 | 75 | 95 | 100 | 100 |
| state_tracking | 8 | 40 | 55 | 70 | 90 | 95 | 100 |
| state_tracking | 16 | 20 | 45 | 50 | 50 | 75 | 100 |
| aggregation | 0 | 0 | 0 | 0 | 0 | 0 | 100 |
| aggregation | 1 | 0 | 0 | 0 | 5 | 20 | 100 |
| aggregation | 2 | 5 | 30 | 55 | 55 | 50 | 100 |
| aggregation | 3 | 10 | 10 | 25 | 70 | 45 | 100 |
| rule_induction | 1 | 0 | 35 | 35 | 40 | 70 | 100 |
| rule_induction | 2 | 5 | 5 | 5 | 5 | 15 | 100 |
| rule_induction | 3 | 0 | 0 | 5 | 5 | 15 | 100 |
| flipped_labels | normal | 80 | 60 | 65 | 100 | 100 | 100 |
| flipped_labels | flipped | 30 | 45 | 50 | 40 | 85 | 100 |

Full per-level numbers, including the probability metric, are in `results/summary.csv`. Raw answers are in `results/raw/`.

## How the models were run

- **Qwen**: `Qwen/Qwen2.5-{size}-Instruct-GGUF`, `q4_k_m` quantization, llama-cpp-python on a 4-core CPU, greedy decoding, max 16 tokens. Average time per item: 1.1s (0.5B) to 9.8s (14B).
- **Claude**: Claude Opus run as a Claude Code subagent (December 2026), told to answer from its own reasoning with no code execution. It has no token probabilities, so it only has an exact-match score. It is a reference point, not a controlled API run.
- The `flipped_labels` prompt was reworded once (the first version ended in `=>`, and the 3B model echoed the record instead of labelling it). All models were rerun on the reworded version; `claude_prompts/batch5_flipped.md` is the version used.

Caveats: 20 items per cell gives a 95% range of about plus or minus 22 points, so differences under about 20 points are not reliable. One model family, 4-bit quantized. Treat it as a demonstration, not a paper.

## Run it yourself

```bash
pip install -r requirements.txt
python download_models.py      # about 15 GB for all five sizes
./run_all.sh                   # or: python run.py 3B
python score.py                # writes results/summary.csv
python charts/make_chart.py    # writes charts/scaling.svg
```

To add a task family, write a generator in `tasks.py` that returns `prompt` and `answer`, and register it in `FAMILIES`.
