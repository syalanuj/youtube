"""Run one GGUF model over all tasks. Records greedy answer + log-prob of the correct answer."""
import json, sys, os, time, math, glob
import numpy as np
from llama_cpp import Llama
from tasks import build, SYS

size = sys.argv[1]
path = glob.glob(f"models/{size}/*.gguf")
path = sorted(path)[0]  # first shard if split
out = f"results/raw/qwen-{size}.jsonl"
os.makedirs("results/raw", exist_ok=True)
done = set()
if os.path.exists(out):
    done = {json.loads(l)["id"] for l in open(out)}
llm = Llama(model_path=path, n_ctx=2048, n_threads=4, logits_all=True, verbose=False, seed=0)

def fmt(p):
    return (f"<|im_start|>system\n{SYS}<|im_end|>\n<|im_start|>user\n{p}<|im_end|>\n<|im_start|>assistant\n")

def lsm(x):
    x = x - x.max(); return x - np.log(np.exp(x).sum())

with open(out, "a") as f:
    for it in build():
        if it["id"] in done: continue
        t0 = time.time()
        pt = fmt(it["prompt"])
        tp = llm.tokenize(pt.encode(), add_bos=False, special=True)
        ta = llm.tokenize(it["answer"].encode(), add_bos=False, special=False)
        llm.reset(); llm.eval(tp + ta)
        sc = np.array(llm.scores[len(tp)-1:len(tp)-1+len(ta)])
        lp = float(sum(lsm(sc[i])[ta[i]] for i in range(len(ta))))
        r = llm.create_completion(pt, max_tokens=16, temperature=0.0, stop=["<|im_end|>", "\n"])
        gen = r["choices"][0]["text"].strip()
        rec = dict(id=it["id"], family=it["family"], level=it["level"], model=f"qwen-{size}",
                   answer=it["answer"], output=gen, logprob=lp, p_correct=math.exp(lp),
                   n_answer_tokens=len(ta), secs=round(time.time()-t0, 2))
        f.write(json.dumps(rec) + "\n"); f.flush()
print("done", size)
