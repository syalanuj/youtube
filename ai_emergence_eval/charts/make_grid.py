"""Render results/scores.csv as a pass/fail dot grid (one row per model, one cell per task run)."""
import pandas as pd, pathlib, html
ROOT = pathlib.Path(__file__).parent.parent
d = pd.read_csv(ROOT / "results" / "scores.csv").sort_values(["task", "run"])
models = [("haiku", "Haiku"), ("sonnet", "Sonnet"), ("opus", "Opus")]
tasks = sorted(d.task.unique(), key=lambda t: (t[0] != "t", t))  # everyday first, then hard
W, left, top, cell, gap_tier = 400, 58, 78, 3.0, 8
rows = []
for i, (m, label) in enumerate(models):
    y = top + i * 50
    rows.append(f'<text x="{left-8}" y="{y+4}" text-anchor="end" class="lab">{label}</text>')
    x = left
    for j, t in enumerate(tasks):
        if j == 18: x += gap_tier
        for _, r in d[(d.model == m) & (d.task == t)].iterrows():
            tip = html.escape(f"{label} · {t} · {r.run}: {'pass' if r.passed else 'fail'}")
            if r.passed:
                rows.append(f'<rect x="{x:.1f}" y="{y-6}" width="{cell}" height="12" rx="1" class="pass"><title>{tip}</title></rect>')
            else:
                rows.append(f'<rect x="{x+0.5:.1f}" y="{y-5.5}" width="{cell-1}" height="11" rx="1" class="fail"><title>{tip}</title></rect>')
                rows.append(f'<text x="{x+cell/2:.1f}" y="{y+20}" text-anchor="middle" class="flab">✗</text>')
            x += cell + 0.55
    p = d[d.model == m]
    rows.append(f'<text x="{left}" y="{y+22}" class="sub">{int(p.passed.sum())} of {len(p)} passed · avg self-confidence {p.confidence.mean():.0f}%</text>')
tier_x = left + 18 * 3 * (cell + 0.55)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="250" viewBox="0 0 {W} 250" role="img" aria-label="Pass/fail grid">
<text x="12" y="22" class="title">Every answer, by model: 26 data engineering tasks × 3 runs</text>
<text x="12" y="40" class="sub">Each bar is one answer. Filled = passed the automatic check.</text>
<text x="{left}" y="{top-16}" class="tier">18 everyday tasks</text>
<text x="{tier_x+gap_tier}" y="{top-16}" class="tier">8 hard</text>
{"".join(rows)}
<text x="12" y="236" class="note">Haiku's 2 misses: same task (business-hours SLA), both a DuckDB type error.</text>
<text x="12" y="248" class="note">Run via Claude Code subagents, Dec 2026. Code: emergence-eval.</text>
</svg>'''
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>
.viz-root{{--surface-1:#ffffff;--text-primary:#191919;--text-secondary:#666666;--series-1:#257de0;--critical:#ec4647}}
body{{margin:0;background:var(--surface-1)}}
svg{{font-family:system-ui,-apple-system,Segoe UI,sans-serif;display:block}}
.title{{font-size:13px;font-weight:600;fill:var(--text-primary)}}
.sub{{font-size:10.5px;fill:var(--text-secondary)}}
.tier{{font-size:10px;fill:var(--text-secondary)}}
.lab{{font-size:12px;font-weight:600;fill:var(--text-primary)}}
.note{{font-size:9.5px;fill:var(--text-secondary)}}
.flab{{font-size:10px;fill:var(--critical);font-weight:700}}
.pass{{fill:var(--series-1)}}
.fail{{fill:var(--surface-1);stroke:var(--critical);stroke-width:1}}
</style></head><body class="viz-root">{svg}</body></html>'''
(ROOT / "charts" / "pass_grid.html").write_text(page)
print("written")
