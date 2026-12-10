import csv, json, sys, time
from transformers import AutoTokenizer, AutoModelForCausalLM
src, outp = sys.argv[1], sys.argv[2]
name = "Qwen/Qwen2.5-1.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

def ask(prompt, n=220):
    enc = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True,
                                  return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=n, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()

rows = list(csv.DictReader(open(src, encoding="utf-8")))
stores = ["Indiranagar", "Koramangala", "HSR Layout", "Whitefield", "Jayanagar"]
facts = {}
for s in stores:
    a = [r for r in rows if r["store"] == s]
    f, l = a[:4], a[-4:]
    of, ol = sum(int(r["orders"]) for r in f), sum(int(r["orders"]) for r in l)
    facts[s] = {"orders_24_weeks": sum(int(r["orders"]) for r in a),
                "order_growth_pct": round((ol - of) / of * 100, 1),
                "late_pct_first_4_weeks": round(sum(float(r["late_pct"]) for r in f) / 4, 1),
                "late_pct_last_4_weeks": round(sum(float(r["late_pct"]) for r in l) / 4, 1)}
TASK = ("Write a 3-sentence summary for the operations head of a grocery delivery company. "
        "Name the store that needs attention and give the numbers that show why.")
raw_text = "\n".join(",".join(r.values()) for r in rows)
res = {"facts": facts}
t0 = time.time()
res["from_raw"] = ask(TASK + "\n\nData (week,store,orders,avg_delivery_min,late_pct,revenue_rs):\n" + raw_text)
res["from_facts"] = ask(TASK + "\nUse only the numbers in these facts. Do not calculate new numbers.\n\nFacts (JSON):\n" + json.dumps(facts, indent=1))
res["email"] = ask("Using only the numbers in these facts, write a short email (greeting, 3 bullet points, one recommended action, sign-off as 'Analytics team') "
                   "to the operations head about delivery performance across the five stores.\n\nFacts (JSON):\n" + json.dumps(facts, indent=1), n=300)
json.dump(res, open(outp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("seconds", round(time.time() - t0))
