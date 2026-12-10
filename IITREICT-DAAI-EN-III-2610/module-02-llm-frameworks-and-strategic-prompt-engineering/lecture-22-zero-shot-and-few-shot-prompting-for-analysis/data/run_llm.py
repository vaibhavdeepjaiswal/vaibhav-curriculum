import csv, sys, json
from transformers import AutoTokenizer, AutoModelForCausalLM
base = sys.argv[1]
name = sys.argv[3]
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

def ask(prompt):
    enc = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True,
                                  return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=20, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()

HEAD = ("Classify this telecom support message into one of these labels: BILL, NET, RECH, SIM.\n"
        "Reply with only the label.\n\n")
def shots(pairs):
    return "".join(f"Message: {m}\nLabel: {l}\n\n" for m, l in pairs)
ZERO = HEAD + "Message: {m}\nLabel:"
FEW = HEAD + shots([("Bill amount is wrong, I am on the 399 plan.", "BILL"),
                    ("Signal is weak on the top floor.", "NET"),
                    ("Internet not working since my recharge this morning.", "RECH"),
                    ("Paid for a 249 recharge, got no data pack.", "RECH"),
                    ("Need a duplicate SIM, mine is damaged.", "SIM")]) + "Message: {m}\nLabel:"
BAL = HEAD + shots([("Bill amount is wrong, I am on the 399 plan.", "BILL"),
                    ("Signal is weak on the top floor.", "NET"),
                    ("Need a duplicate SIM, mine is damaged.", "SIM"),
                    ("Internet not working since my recharge this morning.", "RECH"),
                    ("I want my bill split into two payments.", "BILL"),
                    ("My number was ported but I get no service.", "SIM"),
                    ("Video calls freeze in the market area.", "NET"),
                    ("Paid for a 249 recharge, got no data pack.", "RECH")]) + "Message: {m}\nLabel:"
if __name__ == "__main__":
    rows = list(csv.DictReader(open(f"{base}/data/telnet_tickets.csv", encoding="utf-8")))
    res = []
    for r in rows:
        z = ask(ZERO.format(m=r["message"]))
        f = ask(FEW.format(m=r["message"]))
        b = ask(BAL.format(m=r["message"]))
        res.append({"id": r["ticket_id"], "msg": r["message"], "label": r["label"], "zero": z, "few": f, "bal": b})
        print(r["ticket_id"], r["label"], "|", z, "|", f, "|", b, flush=True)
    json.dump(res, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
