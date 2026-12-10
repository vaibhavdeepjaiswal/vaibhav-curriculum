import csv, sys, time
from transformers import AutoTokenizer, AutoModelForCausalLM
src, outp = sys.argv[1], sys.argv[2]
name = "Qwen/Qwen2.5-1.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

def ask(prompt):
    enc = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True,
                                  return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=10, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()

PROMPT = ("Label the sentiment of this product review as positive, negative or mixed.\n"
          "mixed = the review praises one thing and complains about another.\n"
          "Reply with only the label.\n\nReview: {r}")
rows = list(csv.DictReader(open(src, encoding="utf-8")))
t0 = time.time()
with open(outp, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["review_id", "model_label"])
    for r in rows:
        w.writerow([r["review_id"], ask(PROMPT.format(r=r["review"]))])
print("seconds", round(time.time() - t0))
