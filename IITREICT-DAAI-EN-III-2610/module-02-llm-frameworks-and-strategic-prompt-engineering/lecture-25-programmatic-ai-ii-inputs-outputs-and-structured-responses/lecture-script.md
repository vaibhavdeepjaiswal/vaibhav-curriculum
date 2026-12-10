# <font color='#1d4ed8'>Lecture Script: Programmatic AI II: Inputs, Outputs, and Structured Responses</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Send a ticket as JSON and ask for JSON back | Send structured inputs to an LLM and request structured outputs | 24 |
| 2 | Turn the model's reply into a Python dictionary | Parse a model response such as JSON for use in code | 30 |
| 3 | Catch replies that break the rules | Handle errors and unreliable responses | 30 |
| 4 | Run the call over all 120 tickets and check the result | Loop an LLM call over the rows of a dataset | 24 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> The model is the open model Qwen2.5-1.5B-Instruct, run locally, the same way as last session. One call takes about 15 seconds on a CPU, so the lecture makes one live call. All 120 replies, plus a second try for each reply that broke the rules, were produced by `data/run_llm.py` (1,993 seconds) and saved to `data/model_replies.json`. With an API key, swap `local_llm` for the Claude function from last session; nothing else changes.

---

## <font color='blue'>Scenario</font>

HomePro is an Urban Company-style app for home services: cleaning, plumbing, electricians and salon visits at home. Its complaints desk tags every complaint with three fields so it can be routed and reported on.

| ticket_id | city | complaint | service | issue | refund |
|:--|:--|:--|:--|:--|:--|
| HP5001 | Bengaluru | Booked fan installation. An extra Rs 150 was added at the end. Just flagging this for your team. | electrician | price | no |

> <font color="red">**🎯 Instructor Note**</font> Urban Company is only the setting. Don't say it uses this process or data. The 120 complaints in `data/homepro_complaints.csv` are invented for teaching; the `true_` columns are the desk's own tags, used to check the model.

---

## <font color='blue'>Problem Statement</font>

The desk wants an LLM to tag the complaints so that a program can count them and route them: every plumbing complaint to the plumbing lead, and every refund request to finance.

A free-text reply such as "This looks like an electrician issue about pricing" is easy for a person to read. A program can't use it.

> <font color='purple'>**How do we get answers a program can use from an LLM, and what do we do when the answers break the rules?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "If an LLM returns valid JSON for all 120 tickets, how many tags do you expect to be correct?" Options: "All of them", "Most of them", "About half", "Can't tell without checking". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already know dictionaries, the csv module, `json.loads()`, functions and calling an LLM from code. Each new tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `json.dumps()`, a prompt with fixed keys and allowed values | structured in, structured out |
| 2 | `json.loads()`, `str.removeprefix()`, `json.JSONDecodeError` | reply text to a dictionary |
| 3 | an allowed-values check, a retry, a synonyms dictionary | catch and repair bad replies |
| 4 | a `for` loop with `try`/`except`, `csv.DictWriter` | every row, safely, to a file |

---

## <font color='blue'>How: From One Ticket to a Tagged File</font>

```mermaid
flowchart LR
    A["Topic 1<br>JSON in, JSON out"] --> B["Topic 2<br>Parse the reply"]
    B --> C["Topic 3<br>Catch bad replies"]
    C --> D["Topic 4<br>Loop and check"]
    D --> E["Closing<br>What to trust"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Send a Ticket as JSON and Ask for JSON Back</font> `24 min`

> <font color='purple'>**What should the model receive, and what should it be told to return?**</font>

A **structured input** gives the model labelled fields instead of loose text, so it knows exactly what each piece is. A **structured output** tells the model the exact keys and the allowed values to return, so code can read the answer.

### <font color='green'>Example: the ticket as JSON</font>

> <font color='purple'>**What does one ticket look like when we send it?**</font>

```python
import csv, json
rows = list(csv.DictReader(open("homepro_complaints.csv", encoding="utf-8")))
r = rows[0]
ticket = json.dumps({"ticket_id": r["ticket_id"], "city": r["city"], "complaint": r["complaint"]})
print(ticket)
```

**Output**

```
{"ticket_id": "HP5001", "city": "Bengaluru", "complaint": "Booked fan installation. An extra Rs 150 was added at the end. Just flagging this for your team."}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `json.dumps()` turns a dictionary into JSON text. We send only the fields the model needs; the desk's true tags stay out.

### <font color='green'>Extending it: the prompt that asks for JSON</font>

> <font color='purple'>**How do we tell the model the exact shape of the answer?**</font>

```python
PROMPT = ("You read customer complaints for a home-services app.\n"
          "Return a JSON object with exactly these keys:\n"
          '"service": one of "cleaning", "plumbing", "electrician", "salon"\n'
          '"issue": one of "late", "quality", "price", "behaviour"\n'
          '"refund": "yes" if the customer asks for money back, else "no"\n'
          "Ticket (JSON): {ticket}")
print(PROMPT.format(ticket=ticket).count("\n") + 1, "lines in the prompt")
```

**Output**

```
6 lines in the prompt
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Name the output format and the exact keys.
- **Lines 3 to 5** Give the allowed values for each key, so the answers can be counted.
- **Line 6** `{ticket}` is filled with the JSON ticket by `.format()`.

### <font color='green'>Extending it: one live call</font>

> <font color='purple'>**What comes back?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask: "Will the reply be pure JSON, starting with `{`?" Collect a few guesses before running.

```python
from transformers import AutoTokenizer, AutoModelForCausalLM
tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")
model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")
def local_llm(prompt):
    enc = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True, return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=80, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()
reply = local_llm(PROMPT.format(ticket=ticket))
print(reply.startswith("`" * 3 + "json"), reply.splitlines()[1:-1])
```

**Output**

```
True ['{', '  "service": "electrician",', '  "issue": "price",', '  "refund": "no"', '}']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `local_llm(prompt)` returns the reply text, the same shape as the Claude function from last session.
- **Line 9** The reply starts with a Markdown code fence (three backticks and the word json). The JSON sits between the first and last lines.
- The tags are right for this ticket: electrician, price, no refund.

### <font color='purple'>Quiz 1</font>

**Question:** Why does the prompt list the allowed values for each key, such as "one of cleaning, plumbing, electrician, salon"?

**Options:**
- A) It makes the model reply faster
- B) The JSON format requires a list of values
- C) Code can only count and route the tags if every reply uses the same fixed values
- D) It stops the model adding code fences

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: listing the values doesn't change speed in any way that matters here.
- **B)** Wrong: JSON allows any string as a value.
- **C)** Correct: "electrician", "Electrician" and "electrical work" are three different strings to a program. Fixed values make counting possible.
- **D)** Wrong: the reply above has fences even with the values listed.

---

## <font color='blue'>Topic 2: Turn the Model's Reply into a Python Dictionary</font> `30 min`

> <font color='purple'>**Can `json.loads()` read the reply as it is?**</font>

To **parse** a reply means to turn its text into a Python object, here a dictionary, that code can use.

### <font color='green'>Example: plain `json.loads()`</font>

**Predict before running: What will happen?**

```python
try:
    json.loads(reply)
except json.JSONDecodeError as e:
    print("JSONDecodeError:", e)
```

**Output**

```
JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** The first character is a backtick, not `{`, so it is not valid JSON.
- **Line 3** `json.JSONDecodeError` is the error `json.loads()` raises for text that is not valid JSON. Catching it keeps the program running.

### <font color='green'>Extending it: a `parse()` function</font>

> <font color='purple'>**How do we remove the fences safely?**</font>

```python
def parse(text):
    fence = "`" * 3
    text = text.strip().removeprefix(fence + "json").removeprefix(fence).removesuffix(fence).strip()
    return json.loads(text)
data = parse(reply)
print(data, "| refund:", data["refund"])
```

**Output**

```
{'service': 'electrician', 'issue': 'price', 'refund': 'no'} | refund: no
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Build the three backticks with `"`" * 3`, which is easier to read in code than typing them.
- **Line 3** `removeprefix()` and `removesuffix()` remove the text only if it is there, so a reply without fences passes through unchanged.
- **Line 6** `data` is now a dictionary, so `data["refund"]` works.

### <font color='green'>Extending it: all 120 saved replies</font>

> <font color='purple'>**How many of the saved replies does each method read?**</font>

```python
saved = json.load(open("model_replies.json", encoding="utf-8"))
print(len(saved), "saved replies;", saved[r["ticket_id"]]["first"] == reply)
plain_ok = 0
for v in saved.values():
    try:
        json.loads(v["first"]); plain_ok += 1
    except json.JSONDecodeError:
        pass
print("plain json.loads:", plain_ok, "| parse():", sum(isinstance(parse(v["first"]), dict) for v in saved.values()))
```

**Output**

```
120 saved replies; True
plain json.loads: 0 | parse(): 120
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `True` confirms the live reply matches the saved one for the same ticket.
- **Lines 4 to 8** Plain `json.loads()` read none of the 120 replies, because every reply had fences.
- **Line 9** `parse()` read all 120.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
text = '{"service": "salon", "refund": "no"}'
d = json.loads(text)
print(type(d).__name__, d.get("issue", "missing"))
```

**Options:**
- A) dict missing
- B) KeyError: 'issue'
- C) str missing
- D) dict None

**Correct Answer:** A

**Explanation:**
- **A)** Correct: `json.loads()` returns a dictionary, and `.get()` returns the default "missing" because there is no "issue" key.
- **B)** Wrong: `d["issue"]` would raise `KeyError`; `.get()` does not.
- **C)** Wrong: the text has been parsed into a dictionary.
- **D)** Wrong: `.get()` returns `None` only when no default is given.

---

## <font color='blue'>Topic 3: Catch Replies That Fail the Rules</font> `30 min`

> <font color='purple'>**A reply can be valid JSON and still be unusable. How do we catch that?**</font>

An LLM's reply is **unreliable**: it may add extra text, invent a value, or leave out a key. Code should check every reply before it is stored.

### <font color='green'>Example: check every value against the allowed lists</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask: "Which field do you expect to break most often?"

```python
ALLOWED = {"service": {"cleaning", "plumbing", "electrician", "salon"},
           "issue": {"late", "quality", "price", "behaviour"}, "refund": {"yes", "no"}}
def problems(d):
    return [f"{k}={d.get(k)!r}" for k, ok in ALLOWED.items() if d.get(k) not in ok]
from collections import Counter
bad = Counter(p for v in saved.values() for p in problems(parse(v["first"])))
print(sum(bad.values()), "bad values:", dict(bad))
```

**Output**

```
13 bad values: {"service='hair salon'": 11, "service='haircut'": 2}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3 and 4** `problems(d)` lists every key whose value is missing or not allowed. An empty list means the reply passes.
- **Line 6** `Counter` counts how often each problem appears.
- 107 replies pass. 13 used their own words for "salon", though the prompt listed the allowed values.

### <font color='green'>Extending it: ask again</font>

> <font color='purple'>**The run script sent each failed ticket back with the error. Did a second try help?**</font>

```python
retried = [v for v in saved.values() if v["retry"] is not None]
print(retried[0]["error"])
fixed = sum(not problems(parse(v["retry"])) for v in retried)
print(len(retried), "retried;", fixed, "fixed by asking again")
```

**Output**

```
ValueError: service='hair salon' is not allowed
13 retried; 0 fixed by asking again
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** The retry prompt began with this exact error, then "Reply again with ONLY the JSON object".
- **Line 3** None of the 13 second replies passed: the model said "hair salon" again every time.
- A **retry** helps with random failures. It doesn't help when the model makes the same choice every time, as it does with `do_sample=False`.

### <font color='green'>Extending it: repair known variants in code</font>

> <font color='purple'>**If the mistake is predictable, can code fix it?**</font>

```python
SYNONYMS = {"hair salon": "salon", "haircut": "salon"}
def clean(d):
    d["service"] = SYNONYMS.get(d.get("service"), d.get("service"))
    return d
print(sum(not problems(clean(parse(v["first"]))) for v in saved.values()), "of 120 usable after clean()")
```

**Output**

```
120 of 120 usable after clean()
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Map each known variant to the allowed value.
- **Line 3** `.get(x, x)` returns the mapped value if there is one, otherwise the original, so allowed values pass through unchanged.
- Any new variant still fails `problems()` and is marked for a person to check, instead of being stored.

### <font color='purple'>Quiz 3</font>

**Question:** A model keeps returning "hair salon" instead of "salon", even after three retries. What is the best fix?

**Options:**
- A) Retry ten more times
- B) Store "hair salon" as a fifth service
- C) Delete those tickets from the data
- D) Map "hair salon" to "salon" in code, and mark any other unknown value for a person to check

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: with the same prompt and settings, the model makes the same choice again.
- **B)** Wrong: reports would then split salon complaints across two names.
- **C)** Wrong: those are real complaints that need routing.
- **D)** Correct: a predictable mistake is fixed once in code; anything new is still caught.

---

## <font color='blue'>Topic 4: Run the Call over All 120 Tickets and Check the Result</font> `24 min`

> <font color='purple'>**How do we loop over every row without one bad reply stopping the run?**</font>

### <font color='green'>Example: the loop</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> In a live run, line 4 would call `local_llm(PROMPT.format(ticket=...))` for each row. Here it reads the saved reply for the same row, so it runs in a second.

```python
results = []
for r in rows:
    try:
        d = clean(parse(saved[r["ticket_id"]]["first"]))
        status = "ok" if not problems(d) else "CHECK: " + ", ".join(problems(d))
    except (json.JSONDecodeError, AttributeError) as e:
        d, status = {}, f"CHECK: {type(e).__name__}"
    results.append({"ticket_id": r["ticket_id"], **d, "status": status})
print(len(results), Counter(x["status"] for x in results))
```

**Output**

```
120 Counter({'ok': 120})
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `try` around each row, so one broken reply is recorded and the loop continues.
- **Line 5** Every row gets a `status`: "ok", or "CHECK:" with the reason.
- **Line 6** `AttributeError` covers a reply that parses into something other than a dictionary, such as a list.
- **Line 8** `**d` copies the three tags into the result row.

### <font color='green'>Extending it: valid JSON, but are the tags right?</font>

> <font color='purple'>**Every row is "ok". Does that mean every tag is correct?**</font>

```python
for f in ["service", "issue", "refund"]:
    right = sum(x[f] == r["true_" + f] for x, r in zip(results, rows))
    print(f"{f:<8} {right} of {len(rows)} match the desk's labels")
```

**Output**

```
service  114 of 120 match the desk's labels
issue    115 of 120 match the desk's labels
refund   86 of 120 match the desk's labels
```

<p align="center"><img src="images/json_01_steps.png" alt="Left: usable replies at each step, 0 with plain json.loads, 120 after stripping fences, 107 with allowed values, 120 after clean. Right: fields matching the desk's labels, service 114, issue 115, refund 86 of 120" width="900"></p>

### <font color='green'>Extending it: look at the refund mistakes</font>

> <font color='purple'>**Which way are the 34 refund tags wrong?**</font>

```python
wrong = Counter((r["true_refund"], x["refund"]) for x, r in zip(results, rows) if x["refund"] != r["true_refund"])
print("true -> model:", dict(wrong))
rule = sum(("refund" in r["complaint"].lower()) == (r["true_refund"] == "yes") for r in rows)
print("keyword rule 'refund' in text:", rule, "of", len(rows))
```

**Output**

```
true -> model: {('no', 'yes'): 34}
keyword rule 'refund' in text: 120 of 120
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** All 34 errors go one way: the customer did not ask for money back, but the model said "yes". Finance would get 34 tickets it should not.
- **Line 3** In this data, every refund request uses the word "refund", so a one-line Python rule gets all 120 right. When a simple rule works, use it for that field and keep the model for the fields that need reading.

### <font color='green'>Extending it: write the tagged file</font>

```python
with open("labelled_tickets.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["ticket_id", "service", "issue", "refund", "status"])
    w.writeheader(); w.writerows(results)
print(open("labelled_tickets.csv", encoding="utf-8").read().splitlines()[:3])
```

**Output**

```
['ticket_id,service,issue,refund,status', 'HP5001,electrician,price,no,ok', 'HP5002,electrician,late,no,ok']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `csv.DictWriter` writes a list of dictionaries, one row each, in the column order given.
- The `status` column tells the desk which rows a person must check before routing.

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
replies = ['{"refund": "yes"}', 'Sure! {"refund": "no"}']
ok = 0
for t in replies:
    try:
        json.loads(t); ok += 1
    except json.JSONDecodeError:
        ok -= 1
print(ok)
```

**Options:**
- A) 2
- B) 0
- C) 1
- D) An error stops the loop

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: the second reply starts with "Sure!", which is not valid JSON.
- **B)** Correct: the first reply adds 1 and the second subtracts 1, so the total is 0.
- **C)** Wrong: the `except` branch also changes `ok`, by subtracting 1.
- **D)** Wrong: the error is caught, so the loop finishes.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**Can the desk route complaints from the model's tags?**</font>

### <font color='green'>Outcome</font>

| Step | Result on 120 tickets |
|:--|:--|
| Plain `json.loads()` on the replies | 0 readable: every reply had code fences |
| `parse()` strips the fences | 120 readable |
| Values checked against the allowed lists | 107 pass; 13 say "hair salon" or "haircut" |
| Retry with the error message | 0 of 13 fixed |
| `clean()` maps the known variants | 120 usable |
| Tags compared with the desk's labels | service 114, issue 115, refund 86 |
| Refund from a keyword rule instead | 120 of 120 |

> <font color='green'>**Therefore,**</font> a free-text answer could not be routed by a program. Sending the ticket as JSON, asking for fixed keys and values, then parsing, checking and cleaning every reply gave a usable tag for all 120 tickets. Valid JSON was still not proof of correct tags: the model said "refund: yes" for 34 customers who never asked. Routing uses the model's service and issue tags, the keyword rule for refunds, and a status column that marks anything new for a person.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "Can't tell without checking". In this run, 120 valid replies held 34 wrong refund tags, all in the same direction.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Structured inputs and outputs | Send the record as JSON; name the exact keys and the allowed values in the prompt. |
| Parsing a response | Strip code fences, then `json.loads()`; catch `json.JSONDecodeError` instead of crashing. |
| Handling unreliable responses | Check every value against the allowed lists; retry for random failures; fix predictable variants in code; mark the rest for a person. |
| Looping over a dataset | `try`/`except` inside the loop, a status for every row, then compare a labelled sample before trusting a column. |
| **Practical value** | A desk that read complaints one by one now gets a CSV of tags it can route, with the rows needing a person clearly marked. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
