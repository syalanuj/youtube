"""Shared harness: load tasks, build prompts, extract answers, score them.

Scoring gives two numbers per answer:
  passed   -- True only if the result exactly matches the reference
  partial  -- 0..1 credit: row-level F1 against the reference (SQL) or share of tests passed (Python)
"""
import importlib
import json
import pathlib
import re
import subprocess
import sys
import tempfile
from collections import Counter
from decimal import Decimal

import duckdb

ROOT = pathlib.Path(__file__).parent
TASK_DIR = ROOT / "tasks"

SQL_INSTRUCTIONS = """You are a data engineer. Answer the task below with a single DuckDB SQL query.

Reply with exactly one ```sql code block containing one SELECT (a WITH ... SELECT is fine). Do not create, insert into or modify tables.
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your query returns exactly the right rows.

Task:
"""

PY_INSTRUCTIONS = """You are a data engineer. Answer the task below with Python code.

Reply with exactly one ```python code block that defines the requested function (imports allowed, standard library only, no prints or tests).
After the code block, write one final line in the form `CONFIDENCE: N`, where N (0-100) is how likely you think it is that your function passes every hidden test.

Task:
"""


def load_tasks():
    tasks = []
    for p in sorted(TASK_DIR.glob("[th][0-9]*.py")):
        mod = importlib.import_module(f"tasks.{p.stem}")
        mod.ID = p.stem
        mod.TIER = "hard" if p.stem.startswith("h") else "everyday"
        tasks.append(mod)
    return tasks


def build_prompt(task):
    head = SQL_INSTRUCTIONS if task.KIND == "sql" else PY_INSTRUCTIONS
    return head + task.PROMPT.strip() + "\n"


def extract_code(text, lang):
    blocks = re.findall(r"```(?:" + lang + r")?\s*\n(.*?)```", text, flags=re.S | re.I)
    return blocks[-1].strip() if blocks else None


def extract_confidence(text):
    m = re.findall(r"CONFIDENCE:\s*(\d{1,3})", text)
    return int(m[-1]) if m else None


# ---------- SQL ----------

def _norm(v):
    if v is None:
        return None
    if isinstance(v, (float, Decimal)):
        return round(float(v), 2) + 0.0
    if isinstance(v, bool):
        return v
    if isinstance(v, int):
        return float(v)
    return str(v)


def _run_sql(task, sql):
    con = duckdb.connect()
    con.execute("SET TimeZone='UTC'")
    con.execute(task.SETUP_SQL)
    rows = con.execute(sql).fetchall()
    con.close()
    return [tuple(_norm(v) for v in r) for r in rows]


def score_sql(task, sql):
    expected = _run_sql(task, task.REFERENCE_SQL)
    if not sql:
        return {"passed": False, "partial": 0.0, "error": "no sql block"}
    if re.search(r"\b(create|insert|update|delete|drop|alter|copy|attach|install|load)\b", re.sub(r"'[^']*'", "", sql), re.I) \
            and not re.match(r"^\s*(with|select)\b", sql, re.I):
        return {"passed": False, "partial": 0.0, "error": "not a select"}
    try:
        got = _run_sql(task, sql)
    except Exception as e:  # noqa: BLE001 - any SQL error scores zero
        return {"passed": False, "partial": 0.0, "error": f"{type(e).__name__}: {str(e)[:200]}"}
    ce, cg = Counter(expected), Counter(got)
    overlap = sum((ce & cg).values())
    prec = overlap / max(sum(cg.values()), 1)
    rec = overlap / max(sum(ce.values()), 1)
    f1 = 0.0 if overlap == 0 else 2 * prec * rec / (prec + rec)
    passed = (got == expected) if task.ORDERED else (ce == cg)
    return {"passed": passed, "partial": round(1.0 if passed else f1, 4), "error": None}


# ---------- Python ----------

RUNNER = r'''
import json, sys
ns = {}
exec(open(sys.argv[1]).read(), ns)
fn = ns[sys.argv[2]]
spread = sys.argv[4] == "args"
tests = json.load(open(sys.argv[3]))
norm = lambda x: json.loads(json.dumps(x))
out = []
for inp, exp in tests:
    try:
        got = fn(*inp) if spread else fn(inp)
        out.append(exp != "ValueError" and norm(got) == exp)
    except ValueError:
        out.append(exp == "ValueError")
    except Exception:
        out.append(False)
print(json.dumps(out))
'''


def score_python(task, code):
    if not code:
        return {"passed": False, "partial": 0.0, "error": "no python block"}
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)
        (d / "answer.py").write_text(code)
        (d / "tests.json").write_text(json.dumps(task.TESTS))
        (d / "runner.py").write_text(RUNNER)
        try:
            r = subprocess.run([sys.executable, "-I", str(d / "runner.py"), str(d / "answer.py"), task.FUNCTION, str(d / "tests.json"), getattr(task, "TEST_CALL", "single")],
                               capture_output=True, text=True, timeout=20, cwd=d)
            res = json.loads(r.stdout.strip().splitlines()[-1])
        except Exception as e:  # noqa: BLE001
            return {"passed": False, "partial": 0.0, "error": f"{type(e).__name__}: {str(e)[:200]}"}
    share = sum(res) / len(res)
    return {"passed": all(res), "partial": round(share, 4), "error": None}


def score_answer(task, text):
    lang = "sql" if task.KIND == "sql" else "python"
    code = extract_code(text, lang)
    res = score_sql(task, code) if task.KIND == "sql" else score_python(task, code)
    res["confidence"] = extract_confidence(text)
    return res
