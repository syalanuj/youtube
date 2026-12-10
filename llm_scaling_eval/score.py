import json, glob, csv, collections
SIZES = {"qwen-0.5B":0.5,"qwen-1.5B":1.5,"qwen-3B":3,"qwen-7B":7,"qwen-14B":14,"claude":None}
import re
def norm(s, fam=None):
    s = s.strip().strip(".").strip("`").strip().upper()
    if fam == "flipped_labels":
        m = re.search(r"PASS|FAIL", s); s = m.group(0) if m else s
    return s
rows = []
for f in sorted(glob.glob("results/raw/*.jsonl")):
    for l in open(f):
        r = json.loads(l); r["exact"] = int(norm(r["output"], r["family"]) == norm(r["answer"])); rows.append(r)
g = collections.defaultdict(list)
for r in rows: g[(r["model"], r["family"], r["level"])].append(r)
out = []
for (m,fam,lv), rs in sorted(g.items(), key=lambda k:(k[0][1],k[0][2],SIZES.get(k[0][0]) or 1e9)):
    pc = [r["p_correct"] for r in rs if r.get("p_correct") is not None]
    out.append(dict(model=m, family=fam, level=lv, n=len(rs),
                    exact=round(sum(r["exact"] for r in rs)/len(rs),3),
                    p_correct=round(sum(pc)/len(pc),3) if pc else ""))
with open("results/summary.csv","w",newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
for o in out: print(o)
