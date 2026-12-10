"""Score every saved answer and write results/scores.csv plus a per-model, per-task summary."""
import csv, pathlib
from harness import load_tasks, score_answer
ROOT = pathlib.Path(__file__).parent
ANS = ROOT / "results" / "answers"
MODELS = ["haiku", "sonnet", "opus"]
rows = []
for t in load_tasks():
    for m in MODELS:
        for run in sorted((ANS / m).glob("run*")):
            f = run / f"{t.ID}.md"
            text = f.read_text() if f.exists() else ""
            r = score_answer(t, text)
            rows.append({"task": t.ID, "title": t.TITLE, "category": t.CATEGORY, "model": m, "run": run.name,
                         "passed": int(r["passed"]), "partial": r["partial"], "confidence": r["confidence"], "error": r["error"] or ""})
out = ROOT / "results" / "scores.csv"
with out.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(f"{len(rows)} answers scored -> {out}")
