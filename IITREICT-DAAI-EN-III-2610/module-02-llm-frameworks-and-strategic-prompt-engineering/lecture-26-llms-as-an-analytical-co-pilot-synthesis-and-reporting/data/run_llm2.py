import json, sys, time
from transformers import AutoTokenizer, AutoModelForCausalLM
p = sys.argv[1]
name = "Qwen/Qwen2.5-1.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

def ask(prompt, n):
    enc = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True,
                                  return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=n, do_sample=False)
    new = out[0][enc["input_ids"].shape[1]:]
    return tok.decode(new, skip_special_tokens=True).strip(), len(new)

res = json.load(open(p, encoding="utf-8"))
facts = res["facts"]
worst = max(facts, key=lambda s: facts[s]["late_pct_last_4_weeks"])
others = [facts[s]["late_pct_last_4_weeks"] for s in facts if s != worst]
headline = {"store_needing_attention": worst,
            "late_pct_first_4_weeks": facts[worst]["late_pct_first_4_weeks"],
            "late_pct_last_4_weeks": facts[worst]["late_pct_last_4_weeks"],
            "order_growth_pct": facts[worst]["order_growth_pct"],
            "other_stores_late_pct_range": [min(others), max(others)],
            "other_stores_order_growth_range": [min(facts[s]["order_growth_pct"] for s in facts if s != worst),
                                                max(facts[s]["order_growth_pct"] for s in facts if s != worst)]}
res["headline"] = headline
t0 = time.time()
res["guided"], res["guided_tokens"] = ask(
    "Write a 3-sentence summary for the operations head of a grocery delivery company. "
    "The analysis is already done: state these findings in plain words, using only these numbers, "
    "and end with one recommended action.\n\nFindings (JSON):\n" + json.dumps(headline, indent=1), 160)
res["email_tokens"] = len(tok(res["email"])["input_ids"])
json.dump(res, open(p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("seconds", round(time.time() - t0))
print(res["guided"], res["guided_tokens"], res["email_tokens"])
