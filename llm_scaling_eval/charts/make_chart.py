"""Small multiples: exact-match accuracy vs probability on the correct answer, by model size."""
import csv, collections, json
rows = list(csv.DictReader(open("results/summary.csv")))
MODELS = ["qwen-0.5B","qwen-1.5B","qwen-3B","qwen-7B","qwen-14B"]
LABELS = ["0.5B","1.5B","3B","7B","14B"]
FAMS = [("state_tracking","Replay a change log", None),
        ("aggregation","Run a SQL SUM by hand", None),
        ("rule_induction","Learn a hidden code rule", None),
        ("flipped_labels","Follow flipped labels", "1.0")]
def agg(model, fam, lvl):
    rs = [r for r in rows if r["model"]==model and r["family"]==fam and (lvl is None or r["level"]==lvl)]
    if not rs: return None, None
    ex = sum(float(r["exact"]) for r in rs)/len(rs)
    pcs = [float(r["p_correct"]) for r in rs if r["p_correct"] != ""]
    return ex, (sum(pcs)/len(pcs) if pcs else None)
W, H = 400, 300
pw, ph = 148, 84          # panel plot size
ox, oy = [40, 236], [66, 184]
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter, Helvetica, Arial, sans-serif">')
s.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
s.append('<text x="12" y="20" font-size="13" font-weight="600" fill="#191919">Accuracy by model size, Qwen 2.5 (4-bit) vs Claude Opus</text>')
# legend
s.append('<line x1="12" x2="30" y1="36" y2="36" stroke="#257de0" stroke-width="2"/><circle cx="21" cy="36" r="3" fill="#257de0"/>')
s.append('<text x="34" y="40" font-size="10" fill="#666666">Exact match</text>')
s.append('<line x1="104" x2="122" y1="36" y2="36" stroke="#f47230" stroke-width="2" stroke-dasharray="4 3"/>')
s.append('<text x="126" y="40" font-size="10" fill="#666666">Probability on correct answer</text>')
s.append('<rect x="276" y="32" width="8" height="8" fill="#191919" transform="rotate(45 280 36)"/>')
s.append('<text x="290" y="40" font-size="10" fill="#666666">Claude (exact)</text>')
for i,(fam,title,lvl) in enumerate(FAMS):
    x0, y0 = ox[i%2], oy[i//2]
    s.append(f'<text x="{x0-28}" y="{y0-8}" font-size="11" font-weight="600" fill="#191919">{title}</text>')
    for t in (0, .5, 1):
        y = y0 + ph - t*ph
        s.append(f'<line x1="{x0}" x2="{x0+pw}" y1="{y}" y2="{y}" stroke="#e6e6e6" stroke-width="1"/>')
        s.append(f'<text x="{x0-4}" y="{y+3}" font-size="8" fill="#666666" text-anchor="end">{int(t*100)}%</text>')
    n = len(MODELS)+1
    xs = [x0 + 6 + k*(pw-12)/(n-1) for k in range(n)]
    for k,l in enumerate(LABELS+["Claude"]):
        s.append(f'<text x="{xs[k]}" y="{y0+ph+11}" font-size="8" fill="#666666" text-anchor="middle">{l}</text>')
    ex_pts, pc_pts = [], []
    for k,m in enumerate(MODELS):
        ex, pc = agg(m, fam, lvl)
        if ex is not None: ex_pts.append((xs[k], y0+ph-ex*ph))
        if pc is not None: pc_pts.append((xs[k], y0+ph-pc*ph))
    if pc_pts:
        s.append('<polyline fill="none" stroke="#f47230" stroke-width="2" stroke-dasharray="4 3" points="' + " ".join(f"{a:.1f},{b:.1f}" for a,b in pc_pts) + '"/>')
    if ex_pts:
        s.append('<polyline fill="none" stroke="#257de0" stroke-width="2" points="' + " ".join(f"{a:.1f},{b:.1f}" for a,b in ex_pts) + '"/>')
        for a,b in ex_pts: s.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="3" fill="#257de0" stroke="#fff" stroke-width="1.5"/>')
    if fam == "flipped_labels":
        s.append(f'<text x="{x0+pw-2}" y="{y0+ph/2-3}" font-size="8" fill="#666666" text-anchor="end">coin flip</text>')
    cex, _ = agg("claude", fam, lvl)
    if cex is not None:
        a, b = xs[-1], y0+ph-cex*ph
        s.append(f'<rect x="{a-4}" y="{b-4}" width="8" height="8" fill="#191919" transform="rotate(45 {a} {b})"/>')
s.append(f'<text x="12" y="{H-6}" font-size="8.5" fill="#666666">20 items per difficulty level, averaged. Flipped labels: flipped set only.</text>')
s.append('</svg>')
open("charts/scaling.svg","w").write("\n".join(s))
open("charts/scaling.html","w").write('<!DOCTYPE html><html><body style="margin:0">' + "\n".join(s) + '</body></html>')
