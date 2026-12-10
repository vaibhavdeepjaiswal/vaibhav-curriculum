import csv, sys, json
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], sys.argv[3]]
import run_llm as R
DEFS = ("Classify this telecom support message into one of these labels:\n"
        "BILL = postpaid bills, charges shown on a bill, bill payments and refunds\n"
        "NET = signal, call quality, coverage and data speed\n"
        "RECH = prepaid recharges and plans, including any problem that starts after a recharge\n"
        "SIM = SIM cards, eSIM, KYC, porting and activation\n"
        "Reply with only the label.\n\n")
DEFZ = DEFS + "Message: {m}\nLabel:"
DEFF = DEFS + R.BAL[len(R.HEAD):]
rows = list(csv.DictReader(open(f"{sys.argv[1]}/data/telnet_tickets.csv", encoding="utf-8")))
res = []
for r in rows:
    a = R.ask(DEFZ.format(m=r["message"]))
    b = R.ask(DEFF.format(m=r["message"]))
    res.append({"id": r["ticket_id"], "label": r["label"], "defz": a, "deff": b})
    print(r["ticket_id"], r["label"], "|", a, "|", b, flush=True)
json.dump(res, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(DEFF)
