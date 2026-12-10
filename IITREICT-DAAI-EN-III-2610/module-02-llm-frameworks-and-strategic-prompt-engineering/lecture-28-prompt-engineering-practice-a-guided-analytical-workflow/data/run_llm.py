import csv, json, sys, time
from transformers import AutoTokenizer, AutoModelForCausalLM
src, outp = sys.argv[1], sys.argv[2]
name = "Qwen/Qwen2.5-1.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

def ask(prompt, n=40, system=None):
    msgs = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
    enc = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=n, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()

rows = list(csv.DictReader(open(src, encoding="utf-8")))
res = {}
t0 = time.time()
res["refine"] = ask("Raw question from the customer-experience head: 'Why are people unhappy with our Delhi-Mumbai flights?'\n"
                    "Our data: feedback_id, route (DEL-BOM, DEL-BLR, BOM-BLR), rating (1-5), comment (free text).\n"
                    "Rewrite the raw question as 3 measurable sub-questions that this data can answer. Number them.",
                    200, system="You are a careful data analyst at an airline.")
LABEL = ("Classify the main topic of an airline passenger comment.\n"
         'Reply with only JSON: {{"topic": "<one of delay, crew, food, baggage, seat>"}}\n\n'
         "Examples:\n"
         'Comment: Flight was 2 hours late. -> {{"topic": "delay"}}\n'
         'Comment: The steward was rude. -> {{"topic": "crew"}}\n'
         'Comment: The meal was cold. -> {{"topic": "food"}}\n'
         'Comment: My suitcase was damaged. -> {{"topic": "baggage"}}\n'
         'Comment: No legroom at all. -> {{"topic": "seat"}}\n\n'
         "Comment: {c} ->")
res["labels"] = {r["feedback_id"]: ask(LABEL.format(c=r["comment"])) for r in rows}
res["seconds_labels"] = round(time.time() - t0)
json.dump(res, open(outp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("seconds", round(time.time() - t0))
print(res["refine"])
