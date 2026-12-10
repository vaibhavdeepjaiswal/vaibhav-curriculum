import json, sys, time
from transformers import AutoTokenizer, AutoModelForCausalLM
outp = sys.argv[1]
name = "Qwen/Qwen2.5-1.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

def ask(prompt, n=300):
    enc = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True,
                                  return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=n, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()

SCHEMA = ("Table orders(order_id TEXT, outlet TEXT, day TEXT, hour INTEGER, item TEXT, "
          "qty INTEGER, unit_price INTEGER, unit_cost INTEGER). day is Mon..Sun; hour is 0-23.")
Q = ("Cyber Hub gives a discount on weekday mornings (Mon to Fri, before 11 am). "
     "Is its weekday-morning profit margin lower than the other outlets'? "
     "Profit margin = total profit / total revenue, where revenue = qty * unit_price and "
     "profit = qty * (unit_price - unit_cost).")
res = {}
t0 = time.time()
res["plan"] = ask(f"{SCHEMA}\nQuestion: {Q}\nList the steps of the analysis in 4 short numbered points. No code.", 200)
res["sql"] = ask(f"{SCHEMA}\nQuestion: {Q}\nWrite one SQLite query that returns each outlet and its "
                 "weekday-morning profit margin as a percentage. Reply with only the SQL.", 250)
res["python"] = ask(f"The file teatrail_orders.csv has columns: order_id,outlet,day,hour,item,qty,unit_price,unit_cost.\n"
                    f"Question: {Q}\nWrite short Python using only the csv module that prints each outlet's "
                    "weekday-morning profit margin as a percentage. Reply with only the code.", 350)
BUGGY = ("import csv\nrows = list(csv.DictReader(open('teatrail_orders.csv')))\n"
         "rev = sum(r['qty'] * r['unit_price'] for r in rows)\nprint(rev)")
res["debug_code"] = BUGGY
res["debug"] = ask(f"This Python code fails:\n{BUGGY}\nError: TypeError: can't multiply sequence by non-int of type 'str'\n"
                   "Explain the bug in one sentence and give the fixed code.", 250)
json.dump(res, open(outp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("seconds", round(time.time() - t0))
for k, v in res.items():
    print("=====", k); print(v)
