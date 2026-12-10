"""Check every task: the reference answer must score 1.0, and a deliberately naive answer must not."""
from harness import load_tasks, score_answer

NAIVE = {
    "sql": "```sql\nSELECT 1\n```\nCONFIDENCE: 50",
    "python": "```python\ndef {fn}(x):\n    return None\n```\nCONFIDENCE: 50",
}

ok = True
for t in load_tasks():
    if t.KIND == "sql":
        ref = f"```sql\n{t.REFERENCE_SQL.strip()}\n```\nCONFIDENCE: 90"
        naive = NAIVE["sql"]
    else:
        ref = f"```python\n{t.REFERENCE_CODE.strip()}\n```\nCONFIDENCE: 90"
        naive = NAIVE["python"].format(fn=t.FUNCTION)
    r, n = score_answer(t, ref), score_answer(t, naive)
    good = r["passed"] and r["partial"] == 1.0 and not n["passed"]
    ok &= good
    print(f"{'OK ' if good else 'BAD'} {t.ID:28} ref={r} naive_partial={n['partial']}")
print("ALL OK" if ok else "FAILURES")
