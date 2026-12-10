import csv, sys, json
from transformers import AutoTokenizer, AutoModelForCausalLM
from prompts import V4, week_rows, top_fact
path, outp = sys.argv[1], sys.argv[2]
name = "Qwen/Qwen2.5-1.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)
def ask(prompt, n):
    enc = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True, return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=n, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()
weeks = sorted(set(r["week"] for r in csv.DictReader(open(path, encoding="utf-8"))))
res = []
for w in weeks:
    f = top_fact(week_rows(path, w))
    a = ask(V4.format(**f), 120)
    res.append({"week": w, "v4": a}); print(w, a.replace("\n", " "), flush=True)
json.dump(res, open(outp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
