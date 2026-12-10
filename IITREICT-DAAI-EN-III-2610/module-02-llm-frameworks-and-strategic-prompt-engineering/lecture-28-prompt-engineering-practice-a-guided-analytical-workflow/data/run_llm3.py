import json, sys
from transformers import AutoTokenizer, AutoModelForCausalLM
outp = sys.argv[1]
name = "Qwen/Qwen2.5-1.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

def ask(msgs, n=160):
    enc = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=n, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()

prev = json.load(open(outp.replace("model_replies3", "model_replies2"), encoding="utf-8"))
SYS = "You are a careful data analyst at an airline."
FACTS = ("Facts from 120 passenger comments:\n"
         "- Average rating (1-5): DEL-BOM 2.07, DEL-BLR 2.53, BOM-BLR 2.70.\n"
         "- DEL-BOM: 23 of 45 comments are about delays (51%).\n"
         "- Other two routes: 17 of 75 comments are about delays (23%).\n"
         "- All 40 delay comments have a rating of 1 or 2.\n")
first = FACTS + ("\nWrite 3 sentences for the customer-experience head explaining why "
                 "Delhi-Mumbai passengers are unhappy. Use only the facts above and quote the numbers.")
FIX = ("Three problems in your draft:\n"
       "1. 'Cancellations' are not in the facts. Remove them.\n"
       "2. DEL-BLR is Delhi-Bengaluru, not Delhi-Mumbai. Only DEL-BOM is Delhi-Mumbai.\n"
       "3. 51% and 23% are shares of comments, not of flights.\n"
       "Rewrite the 3 sentences.")
msgs = [{"role": "system", "content": SYS}, {"role": "user", "content": first},
        {"role": "assistant", "content": prev["insight"]}, {"role": "user", "content": FIX}]
res = {"revised": ask(msgs)}
json.dump(res, open(outp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(res["revised"])
