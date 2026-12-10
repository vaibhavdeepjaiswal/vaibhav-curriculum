import json, sys, time
from transformers import AutoTokenizer, AutoModelForCausalLM
p = sys.argv[1]
name = "Qwen/Qwen2.5-1.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

def chat(msgs, n=250):
    enc = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=n, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()

res = json.load(open(p, encoding="utf-8"))
SCHEMA = ("Table orders(order_id TEXT, outlet TEXT, day TEXT, hour INTEGER, item TEXT, "
          "qty INTEGER, unit_price INTEGER, unit_cost INTEGER). day is Mon..Sun; hour is 0-23.")
Q = ("Cyber Hub gives a discount on weekday mornings (Mon to Fri, before 11 am). "
     "Is its weekday-morning profit margin lower than the other outlets'? "
     "Profit margin = total profit / total revenue, where revenue = qty * unit_price and "
     "profit = qty * (unit_price - unit_cost).")
first = (f"{SCHEMA}\nQuestion: {Q}\nWrite one SQLite query that returns each outlet and its "
         "weekday-morning profit margin as a percentage. Reply with only the SQL.")
FEEDBACK_SQL = ("This fails in SQLite: OperationalError near \"FROM\": syntax error. "
                "SQLite has no EXTRACT. hour is already an integer, and day holds text such as 'Mon'. "
                "Also, the margin must use profit and revenue, not qty alone. "
                "Filter with WHERE day IN ('Mon','Tue','Wed','Thu','Fri') AND hour < 11, "
                "then return outlet and SUM(profit) * 100.0 / SUM(revenue). Reply with only the SQL.")
t0 = time.time()
res["sql_2"] = chat([{"role": "user", "content": first}, {"role": "assistant", "content": res["sql"]},
                     {"role": "user", "content": FEEDBACK_SQL}])
dbg = (f"This Python code fails:\n{res['debug_code']}\nError: TypeError: can't multiply sequence by non-int of type 'str'\n"
       "Explain the bug in one sentence and give the fixed code.")
FEEDBACK_DBG = ("Your fix fails: ValueError: invalid literal for int() with base 10: 'TT9001'. "
                "Only qty and unit_price are numbers; order_id, outlet, day and item are text. "
                "Give the smallest fix to the original 4 lines. Reply with only the code.")
res["debug_2"] = chat([{"role": "user", "content": dbg}, {"role": "assistant", "content": res["debug"]},
                       {"role": "user", "content": FEEDBACK_DBG}], 150)
json.dump(res, open(p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("seconds", round(time.time() - t0))
print(res["sql_2"]); print("====="); print(res["debug_2"])
