"""Task generators. Each returns dicts: family, level, prompt, answer (string)."""
import random, string

SYS = "Answer with only the final answer, nothing else."

def state_tracking(rng, n_ops):
    # CDC log replay: track state of keys through inserts/updates/deletes.
    keys = rng.sample(["A1","B7","C3","D9","E2","F5"], 4)
    state, lines = {}, []
    for _ in range(n_ops):
        k = rng.choice(keys)
        if k not in state:
            v = rng.randint(10, 99); state[k] = v; lines.append(f"INSERT {k} = {v}")
        elif rng.random() < 0.2:
            del state[k]; lines.append(f"DELETE {k}")
        else:
            if rng.random() < 0.5:
                v = rng.randint(10, 99); state[k] = v; lines.append(f"UPDATE {k} = {v}")
            else:
                d = rng.randint(1, 9); state[k] += d; lines.append(f"UPDATE {k} += {d}")
    live = [k for k in keys if k in state]
    if not live:
        return state_tracking(rng, n_ops)
    # prefer a key touched more than once
    q = max(live, key=lambda k: sum(k in l for l in lines) + rng.random())
    prompt = ("A table starts empty. Apply this change log in order:\n" + "\n".join(lines) +
              f"\n\nWhat is the final value of {q}?")
    return dict(prompt=prompt, answer=str(state[q]))

def aggregation(rng, n_conds):
    regions, statuses, chans = ["north","south","east","west"], ["paid","refunded"], ["web","store"]
    rows = []
    for i in range(12):
        rows.append(dict(id=100+i, region=rng.choice(regions), status=rng.choice(statuses),
                         channel=rng.choice(chans), amount=rng.randint(1, 30)))
    table = "id | region | status | channel | amount\n" + "\n".join(
        f"{r['id']} | {r['region']} | {r['status']} | {r['channel']} | {r['amount']}" for r in rows)
    conds = [("status", "paid"), ("region", rng.choice(regions)), ("channel", rng.choice(chans)),
             ("amount_gt", rng.randint(8, 15))]
    use = conds[:n_conds]
    def ok(r):
        for c, v in use:
            if c == "amount_gt":
                if not r["amount"] > v: return False
            elif r[c] != v: return False
        return True
    ans = sum(r["amount"] for r in rows if ok(r))
    words = []
    for c, v in use:
        words.append(f"amount > {v}" if c == "amount_gt" else f"{c} = '{v}'")
    q = "SELECT SUM(amount) FROM orders" + (" WHERE " + " AND ".join(words) if words else "")
    prompt = f"Table orders:\n{table}\n\nWhat does this query return? (0 if no rows match)\n{q}"
    return dict(prompt=prompt, answer=str(ans))

PRIMS = {
    "reverse": lambda s: s[::-1],
    "upper_shift": lambda s: "".join(chr((ord(c)-65+1)%26+65) if c.isalpha() else c for c in s),
    "swap_halves": lambda s: s[len(s)//2:] + s[:len(s)//2],
    "drop_digits": lambda s: "".join(c for c in s if not c.isdigit()),
    "double_first": lambda s: s[0] + s,
}

def rule_induction(rng, n_prims):
    names = rng.sample(list(PRIMS), n_prims)
    def f(s):
        for n in names: s = PRIMS[n](s)
        return s
    def code():
        return "".join(rng.choice(string.ascii_uppercase) for _ in range(4)) + "".join(rng.choice(string.digits) for _ in range(2))
    shots = [code() for _ in range(6)]
    x = code()
    ex = "\n".join(f"{s} -> {f(s)}" for s in shots)
    prompt = ("A legacy system transforms product codes with a fixed hidden rule. Examples:\n" + ex +
              f"\n\nApply the same rule:\n{x} ->")
    return dict(prompt=prompt, answer=f(x))

def flipped_labels(rng, flip_frac):
    # Records are obviously valid/invalid; in-context labels may be flipped.
    def rec(valid):
        if valid:
            return f"order_id={rng.randint(1000,9999)}, qty={rng.randint(1,9)}, price={rng.randint(5,90)}.00, email=user{rng.randint(1,99)}@shop.com"
        bad = rng.choice(["qty=-%d" % rng.randint(1,9), "price=-%d.00" % rng.randint(5,90), "email=not-an-email"])
        base = {"qty": f"qty={rng.randint(1,9)}", "price": f"price={rng.randint(5,90)}.00", "email": f"email=user{rng.randint(1,99)}@shop.com"}
        base[bad.split("=")[0]] = bad
        return f"order_id={rng.randint(1000,9999)}, {base['qty']}, {base['price']}, {base['email']}"
    flip = rng.random() < flip_frac
    lab = lambda v: ("PASS" if v else "FAIL") if not flip else ("FAIL" if v else "PASS")
    shots = [(v, rec(v)) for v in [True, False, True, False, False, True, True, False]]
    rng.shuffle(shots)
    target_v = rng.random() < 0.5
    ex = "\n".join(f"{r} => {lab(v)}" for v, r in shots)
    prompt = ("Label each record PASS or FAIL, following the labelling convention shown in the examples.\n" + ex +
              f"\n\nWhat is the label for this record? Answer PASS or FAIL.\n{rec(target_v)}")
    return dict(prompt=prompt, answer=lab(target_v), flipped=flip)

FAMILIES = {
    "state_tracking": (state_tracking, [2, 4, 8, 16]),
    "aggregation": (aggregation, [0, 1, 2, 3]),
    "rule_induction": (rule_induction, [1, 2, 3]),
    "flipped_labels": (flipped_labels, [0.0, 1.0]),
}

def build(n_per_level=20, seed=7):
    items = []
    for fam, (gen, levels) in FAMILIES.items():
        for lv in levels:
            rng = random.Random(f"{seed}-{fam}-{lv}")
            for i in range(n_per_level):
                d = gen(rng, lv); d.update(family=fam, level=lv, idx=i, id=f"{fam}-{lv}-{i}")
                items.append(d)
    return items

if __name__ == "__main__":
    import json
    its = build()
    print(len(its))
    for fam in FAMILIES:
        ex = [i for i in its if i["family"] == fam][-1]
        print("=" * 20, fam, ex["level"]); print(ex["prompt"]); print("ANSWER:", ex["answer"])
