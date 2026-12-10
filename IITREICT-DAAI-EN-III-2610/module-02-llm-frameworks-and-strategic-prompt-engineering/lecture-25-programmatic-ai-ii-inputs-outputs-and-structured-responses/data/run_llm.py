import csv, json, sys, time
from transformers import AutoTokenizer, AutoModelForCausalLM
src, outp = sys.argv[1], sys.argv[2]
name = "Qwen/Qwen2.5-1.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

def ask(prompt):
    enc = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True,
                                  return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=80, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()

PROMPT = ("You read customer complaints for a home-services app.\n"
          "Return a JSON object with exactly these keys:\n"
          '"service": one of "cleaning", "plumbing", "electrician", "salon"\n'
          '"issue": one of "late", "quality", "price", "behaviour"\n'
          '"refund": "yes" if the customer asks for money back, else "no"\n'
          "Ticket (JSON): {ticket}")
RETRY = ("Your last reply could not be used: {err}\n"
         "Reply again with ONLY the JSON object, no other text.\n" + PROMPT)
ALLOWED = {"service": {"cleaning", "plumbing", "electrician", "salon"},
           "issue": {"late", "quality", "price", "behaviour"}, "refund": {"yes", "no"}}

def parse(text):
    fence = "`" * 3
    text = text.strip().removeprefix(fence + "json").removeprefix(fence).removesuffix(fence).strip()
    d = json.loads(text)
    for k, ok in ALLOWED.items():
        if d.get(k) not in ok:
            raise ValueError(f"{k}={d.get(k)!r} is not allowed")
    return d

rows = list(csv.DictReader(open(src, encoding="utf-8")))
res = {}
t0 = time.time()
for r in rows:
    ticket = json.dumps({"ticket_id": r["ticket_id"], "city": r["city"], "complaint": r["complaint"]})
    first = ask(PROMPT.format(ticket=ticket))
    rec = {"first": first, "retry": None}
    try:
        parse(first)
    except Exception as e:
        rec["error"] = f"{type(e).__name__}: {e}"
        rec["retry"] = ask(RETRY.format(err=rec["error"], ticket=ticket))
    res[r["ticket_id"]] = rec
json.dump(res, open(outp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("seconds", round(time.time() - t0), "retries", sum(v["retry"] is not None for v in res.values()))
