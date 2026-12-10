import json, glob
from tasks import build
items = {i["id"]: i for i in build()}
ans = {}
for f in sorted(glob.glob("results/claude/batch[1-4].jsonl")):
    for l in open(f):
        if l.strip(): r = json.loads(l); ans[r["id"]] = r["output"]
for l in open("results/claude/batch5_flipped.jsonl"):  # revised label prompt
    if l.strip(): r = json.loads(l); ans[r["id"]] = r["output"]
with open("results/raw/claude.jsonl", "w") as out:
    for i, it in items.items():
        out.write(json.dumps(dict(id=i, family=it["family"], level=it["level"], model="claude",
              answer=it["answer"], output=str(ans[i]), p_correct=None)) + "\n")
