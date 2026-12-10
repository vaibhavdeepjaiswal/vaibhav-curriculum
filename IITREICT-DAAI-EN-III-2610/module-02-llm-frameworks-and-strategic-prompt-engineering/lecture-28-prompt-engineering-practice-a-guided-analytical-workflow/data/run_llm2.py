import json, sys, time
from transformers import AutoTokenizer, AutoModelForCausalLM
outp = sys.argv[1]
name = "Qwen/Qwen2.5-1.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

def ask(prompt, n=160, system=None):
    msgs = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
    enc = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=n, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()

SYS = "You are a careful data analyst at an airline."
FACTS = ("Facts from 120 passenger comments:\n"
         "- Average rating (1-5): DEL-BOM 2.07, DEL-BLR 2.53, BOM-BLR 2.70.\n"
         "- DEL-BOM: 23 of 45 comments are about delays (51%).\n"
         "- Other two routes: 17 of 75 comments are about delays (23%).\n"
         "- All 40 delay comments have a rating of 1 or 2.\n")
res = {}
t0 = time.time()
res["no_data"] = ask("Why are people unhappy with our Delhi-Mumbai flights? Answer in 3 sentences.", system=SYS)
res["insight"] = ask(FACTS + "\nWrite 3 sentences for the customer-experience head explaining why "
                     "Delhi-Mumbai passengers are unhappy. Use only the facts above and quote the numbers.", system=SYS)
res["seconds"] = round(time.time() - t0)
json.dump(res, open(outp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
for k, v in res.items(): print("=====", k); print(v)
