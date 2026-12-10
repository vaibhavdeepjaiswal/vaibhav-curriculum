# <font color='#1d4ed8'>Lecture Script: Structured Prompting: Instructions, Roles, Constraints, Iteration</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Add a role, instructions and rules to a one-line prompt | Structure a prompt with explicit instructions, a role, and constraints | 30 |
| 2 | Score each version on 12 weeks, then change one thing | Iterate a prompt to improve the result | 26 |
| 3 | Ask for JSON and read it safely in Python | Control the output format for downstream use | 30 |
| 4 | Turn the best version into a weekly function | Build a reusable prompt for a recurring analytical task | 22 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> As in the last session, this uses the open model Qwen2.5-1.5B-Instruct, so every reply shown is a real reply. Each live call takes 10 to 30 seconds on a Colab CPU. Scoring all 12 weeks live is too slow for class, so Topics 2 to 4 read the saved replies in `data/model_replies.json`. A larger model such as ChatGPT or Claude makes fewer of these mistakes, but the method of finding and fixing them is the same.

---

## <font color='blue'>Scenario</font>

StyleCart is a Myntra-style fashion store. Every Monday, its analyst sends category managers a short update on last week's returns. The data has one row per category per week:

| week | category | orders | returns | top_reason |
|:--|:--|:-:|:-:|:--|
| 2026-W37 | Jeans | 291 | 66 | size too small |
| 2026-W37 | Kurtas | 270 | 59 | colour differs from photo |

There are 10 categories and 12 weeks, so 120 rows. The update must name the category with the **highest return rate** (returns ÷ orders), its main reason, and one action.

> <font color="red">**🎯 Instructor Note**</font> Myntra is only the setting. Don't say it uses this process or data. The 120 rows in `data/stylecart_returns.csv` are invented for teaching. The model replies are real outputs on that invented data.

---

## <font color='blue'>Problem Statement</font>

The analyst wanted an LLM to write the update each week. The first prompt, "Summarise this week's returns data", gave a paragraph of 50 to 124 words with no clear answer.

A tidier prompt gave 3 neat bullets every week. But in 10 of the 12 weeks, it named the wrong category, once calling Sarees the highest at "66%" when Sarees' real rate was 10.7%.

> <font color='purple'>**How do we build a prompt that gives the right facts in the right shape every week, and know that it does?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "A reply comes back in perfect format: 3 bullets, under 60 words. How sure can you be that its numbers are right?" Options: "Very sure", "Fairly sure", "Not sure at all until I check", "Sure if the model is large". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Last session we compared prompts by scoring them on labelled data. Today we build one prompt step by step. Each tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | role, task, rules, format in one prompt | tell the model who it is, what to do and what not to do |
| 2 | a scoring loop over 12 saved replies | change one thing, measure, repeat |
| 3 | `json.loads()`, a `parse()` function | turn a reply into a Python dictionary |
| 4 | a template with `{placeholders}`, a function | the same prompt every Monday, new data each time |

---

## <font color='blue'>How: Four Versions of One Prompt</font>

```mermaid
flowchart LR
    A["Topic 1<br>Structure"] --> B["Topic 2<br>Measure and iterate"]
    B --> C["Topic 3<br>JSON output"]
    C --> D["Topic 4<br>Reusable function"]
    D --> E["Closing<br>12 of 12 weeks"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Add a Role, Instructions and Rules to a One-Line Prompt</font> `30 min`

> <font color='purple'>**What does the model do with a one-line request, and what changes when we structure it?**</font>

A **structured prompt** has labelled parts:

| Part | Purpose | Example |
|:--|:--|:--|
| **Role** | Who the model should act as | You are a returns analyst at an online fashion store |
| **Instructions** | The exact task, with the measure named | Name the category with the highest return RATE |
| **Constraints** | Limits and must-nots | Use only the data; at most 60 words |
| **Format** | The shape of the reply | Exactly 3 bullets: rate, reason, action |

### <font color='green'>Example: one week of data and a one-line prompt</font>

> <font color='purple'>**What does the model write when we only say "summarise"?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Start the model cell before class. Ask: "Will the reply tell a manager which category to act on?"

```python
import csv
rows = list(csv.DictReader(open("stylecart_returns.csv", encoding="utf-8")))
week = [r for r in rows if r["week"] == "2026-W37"]
lines = [f"{r['category']},{r['orders']},{r['returns']},{r['top_reason']}" for r in week]
table = "category,orders,returns,top_reason\n" + "\n".join(lines)
print(len(rows), "rows,", len(week), "in week 37")
print(table[:105])
```

**Output**

```
120 rows, 10 in week 37
category,orders,returns,top_reason
Jeans,291,66,size too small
Kurtas,270,59,colour differs from photo
Sn
```

```python
from transformers import AutoTokenizer, AutoModelForCausalLM
name = "Qwen/Qwen2.5-1.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)
def ask(prompt, n):
    enc = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True, return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=n, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()
v1_reply = ask("Summarise this week's returns data.\n\n" + table, 300)
print(len(v1_reply.split()), "words:", v1_reply[:240])
```

**Output**

```
67 words: This week's returns data shows that customers have returned items due to size issues (size too small), color discrepancies (colour differs from photo), and fit problems (fit not as expected). The top reasons for returns include jeans, kurta
```

#### <font color='#c2410c'>Code Explanation</font>

- **First block, lines 3 to 5** Keep week 37's 10 rows and turn them into CSV text for the prompt.
- **Second block, lines 5 to 8** `ask(prompt, n)` sends one user message and returns at most `n` new tokens. `do_sample=False` gives the same reply every run.
- **Line 9** Version 1: a one-line request plus the data.
- The reply describes reasons in general and lists categories, but never says which category has the highest return rate.

### <font color='green'>Extending it: version 2 with role, rules and format</font>

> <font color='purple'>**Does a structured prompt fix the shape, and the facts?**</font>

```python
v2 = ("You are a returns analyst at an online fashion store.\n"
      "Task: write this week's returns update for the category managers.\n"
      "Rules:\n- Name the category with the highest return RATE (returns divided by orders), not the most returns.\n"
      "- Use only the numbers in the data.\n- At most 60 words.\n"
      "Format: exactly 3 bullet points, each starting with '- ': highest return rate, main reason, suggested action.\n\n"
      "DATA:\n")
print(ask(v2 + table, 160))
```

**Output**

```
- **Highest Return Rate:** Sarees (66%)
- **Main Reason:** Size Too Small
- **Suggested Action:** Offer size exchanges or refunds to customers who received items that did not fit properly.
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Role. **Line 2** Task. **Lines 3 to 5** Constraints, including the exact measure. **Line 6** Format.
- The shape is now exactly what we asked for: 3 bullets, well under 60 words.

### <font color='green'>Extending it: check the fact yourself</font>

> <font color='purple'>**Is Sarees really at 66%?**</font>

```python
rates = []
for r in week:
    rates.append((round(int(r["returns"]) / int(r["orders"]) * 100, 1), r["category"], r["returns"]))
rates.sort(reverse=True)
print(rates[:3])
print([x for x in rates if x[1] == "Sarees"])
```

**Output**

```
[(22.7, 'Jeans', '66'), (21.9, 'Kurtas', '59'), (19.5, 'Dresses', '82')]
[(10.7, 'Sarees', '66')]
```

#### <font color='#c2410c'>Logic Explanation</font>

- Jeans has the highest rate, 22.7%. Sarees is at 10.7%.
- Sarees had **66 returns**, and so did Jeans. The model turned a count into a percentage and attached it to the wrong category.
- A structured prompt controlled the **shape** of the reply. It did not make the **arithmetic** right.

### <font color='purple'>Quiz 1</font>

**Question:** A prompt is stored as parts in a dictionary. What does this print?

```python
parts = {"role": "You are a returns analyst.", "rule": "At most 60 words."}
print(len(parts), parts["rule"].split()[2])
```

**Options:**
- A) 2 most
- B) 2 60
- C) 4 60
- D) 2 words.

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: "most" is at position 1. Position 2 is "60".
- **B)** Correct: 2 keys, and `"At most 60 words.".split()` is ['At', 'most', '60', 'words.'], so position 2 is '60'.
- **C)** Wrong: `len()` of a dictionary counts its keys, which is 2.
- **D)** Wrong: "words." is at position 3.

---

## <font color='blue'>Topic 2: Score Each Version on 12 Weeks, Then Change One Thing</font> `26 min`

> <font color='purple'>**One good-looking reply proves little. How does each version do across all 12 weeks?**</font>

**Iterating** a prompt means: run it, score it against a clear test, change **one** thing, and score again. The mentor saved the model's replies to every version for all 12 weeks.

### <font color='green'>Example: the true answer for every week</font>

> <font color='purple'>**Which category truly had the highest return rate each week?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask how many different categories will top the list across 12 weeks. Answer: 3.

```python
import csv, json
rows = list(csv.DictReader(open("stylecart_returns.csv", encoding="utf-8")))
replies = json.load(open("model_replies.json", encoding="utf-8"))
truth = {}
for r in rows:
    rate = int(r["returns"]) / int(r["orders"])
    if r["week"] not in truth or rate > truth[r["week"]][0]:
        truth[r["week"]] = (rate, r["category"])
print(len(replies), "weeks;", sorted(set(c for _, c in truth.values())))
```

**Output**

```
12 weeks; ['Dresses', 'Jeans', 'Sneakers']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `json.load()` reads the saved replies: a list of 12 dictionaries with keys `week`, `v1`, `v2`, `v3`, `v4`.
- **Lines 4 to 8** For each week, keep the highest rate seen so far and its category. This is our answer key.

### <font color='green'>Extending it: score versions 1 and 2</font>

> <font color='purple'>**How often is the shape right, and how often is the category right?**</font>

```python
v1_words = [len(x["v1"].split()) for x in replies]
v2_shape = sum(x["v2"].count("\n- ") == 2 and x["v2"].startswith("- ") for x in replies)
v2_right = sum(truth[x["week"]][1] in x["v2"].split("\n")[0] for x in replies)
print("v1 words:", min(v1_words), "to", max(v1_words))
print("v2 in 3 bullets:", v2_shape, "of 12; right category:", v2_right, "of 12")
```

**Output**

```
v1 words: 50 to 124
v2 in 3 bullets: 12 of 12; right category: 2 of 12
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** A reply has the right shape if it starts with "- " and has exactly two more lines starting with "- ".
- **Line 3** The right category must appear in the first bullet.

#### <font color='#c2410c'>Logic Explanation</font>

- Version 1 varies from 50 to 124 words: no constraints, no consistency.
- Version 2 is perfect on shape and poor on facts, 2 of 12. Our test shows **what** to change next: the model can't compute rates reliably from raw counts.
- Version 3 changes one thing: Python calculates the rates and sorts them, and the model only reads the table.

### <font color='purple'>Quiz 2</font>

**Question:** This is how our test checks the shape of a reply. What does it print?

```python
reply = "- Rate: Jeans 22.7%\n- Reason: size too small\n- Action: add a size chart"
print(reply.count("\n- ") == 2 and reply.startswith("- "))
```

**Options:**
- A) False
- B) 3
- C) True
- D) 2

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: both conditions hold, so the result is True.
- **B)** Wrong: `==` and `and` give True or False, not a count.
- **C)** Correct: there are 2 "\n- " (before bullets 2 and 3), and the reply starts with "- ".
- **D)** Wrong: 2 is what `.count()` returns, but it is then compared with `== 2`.

---

## <font color='blue'>Topic 3: Ask for JSON and Read It Safely in Python</font> `30 min`

> <font color='purple'>**Bullets are for people. What format can a program read without guessing?**</font>

**JSON** stores data as named fields, like a Python dictionary: `{"category": "Jeans", "return_rate_pct": 22.7}`. Version 3 asks for a JSON object with four keys, so the next program can read each field directly.

### <font color='green'>Example: read a version 3 reply</font>

> <font color='purple'>**Can `json.loads()` read the reply as it is?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Point at the backticks at the start of the reply before running. Ask: "Is that part of JSON?"

```python
print(replies[0]["v3"].startswith("`" * 3), replies[0]["v3"].splitlines()[1:3])
json.loads(replies[0]["v3"])
```

**Output** (one line, then the last line of the error)

```
True ['{', '  "category": "Jeans",']
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** The reply starts with three backticks, and the JSON only begins on the next line. That first line, three backticks and the word "json", is a **code fence**, which chat tools use to display code.
- **Line 2** `json.loads()` needs pure JSON, so the fence makes it fail at the very first character. All 12 version 3 replies had this fence.

### <font color='green'>Extending it: a safe `parse()` function</font>

> <font color='purple'>**How do we read the JSON even when it comes wrapped in a fence?**</font>

```python
def parse(text):
    fence = "`" * 3
    text = text.strip().removeprefix(fence + "json").removeprefix(fence).removesuffix(fence)
    return json.loads(text)
d = parse(replies[0]["v3"])
print(type(d).__name__, d["category"], d["return_rate_pct"])
```

**Output**

```
dict Jeans 22.7
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Three backticks, built with `*` so the code stays easy to read.
- **Line 3** Remove spaces, then a leading fence with "json" or a bare fence, then a trailing fence. If there is no fence, nothing is removed.
- **Line 4** What remains is pure JSON, and `json.loads()` turns it into a dictionary.
- **Line 6** Now each field is a normal dictionary lookup, and the rate is a number, not text.

### <font color='green'>Extending it: score version 3</font>

> <font color='purple'>**With the rates given and JSON out, how often is the category right?**</font>

```python
v3_right = 0
for x in replies:
    d = parse(x["v3"])
    v3_right += d["category"] == truth[x["week"]][1]
print("v3 parsed: 12 of 12; right category:", v3_right, "of 12")
```

**Output**

```
v3 parsed: 12 of 12; right category: 6 of 12
```

#### <font color='#c2410c'>Logic Explanation</font>

- Every reply now parses, so the **format** problem is solved by the prompt plus `parse()`.
- The model still picked the wrong row in 6 weeks, even though the table was sorted with the answer on top. This small model leans towards "Jeans", the most common winner.
- Next change: don't ask the model to find the fact at all. Python finds it; the model only writes the action.

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
import json
print(json.loads('{"rate": 22.7}')["rate"] + 1)
```

**Options:**
- A) 23.7
- B) 22.71
- C) An error, because "rate" is text
- D) {"rate": 23.7}

**Correct Answer:** A

**Explanation:**
- **A)** Correct: `json.loads()` gives a dictionary, and 22.7 inside JSON becomes a float, so adding 1 gives 23.7.
- **B)** Wrong: this treats the 1 as text joined on.
- **C)** Wrong: the key is text, but its value is a number.
- **D)** Wrong: indexing with `["rate"]` returns just the value.

---

## <font color='blue'>Topic 4: Turn the Best Version into a Weekly Function</font> `22 min`

> <font color='purple'>**How do we run the same prompt every Monday with only the data changing?**</font>

A **reusable prompt** is a fixed template with `{placeholders}`, filled from the data by code. Everything that must be exact is computed in Python. The model gets only the writing task.

### <font color='green'>Example: let Python find the fact</font>

> <font color='purple'>**Which category tops week 39?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask why the function returns a dictionary. Answer: so its keys can fill the template's placeholders.

```python
def top_fact(week_rows):
    best = week_rows[0]
    for r in week_rows:
        if int(r["returns"]) / int(r["orders"]) > int(best["returns"]) / int(best["orders"]):
            best = r
    rate = round(int(best["returns"]) / int(best["orders"]) * 100, 1)
    return {"category": best["category"], "rate": rate, "reason": best["top_reason"]}
print(top_fact([r for r in rows if r["week"] == "2026-W39"]))
```

**Output**

```
{'category': 'Dresses', 'rate': 29.0, 'reason': 'damaged in transit'}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2 to 5** Start with the first row and keep whichever row has the higher return rate.
- **Line 7** Return the three facts the update needs, with names matching the template's placeholders.

### <font color='green'>Extending it: the reusable template and function</font>

> <font color='purple'>**What does one call of the weekly function return?**</font>

```python
V4 = ("You are a returns analyst at an online fashion store.\n"
      "This week's highest return rate: {category}, {rate}% of orders returned. Main reason: {reason}.\n"
      "Write one suggested action for the category manager, at most 20 words.\n"
      "Reply with only a JSON object, with no code fences, using these keys: "
      '"category", "return_rate_pct", "main_reason", "action".')
def weekly_report(w):
    fact = top_fact([r for r in rows if r["week"] == w])
    return parse(ask(V4.format(**fact), 120))
print(weekly_report("2026-W39"))
```

**Output**

```
{'category': 'Dresses', 'return_rate_pct': 29.0, 'main_reason': 'damaged in transit', 'action': 'Review shipping and handling policies to ensure proper packaging and insurance coverage.'}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 5** The template. The facts arrive as placeholders; the model writes only the action.
- **Line 8** `V4.format(**fact)` fills `{category}`, `{rate}` and `{reason}` from the dictionary. Then `ask()` calls the model, and `parse()` reads the JSON.
- The prompt said "no code fences", and the model added them anyway in all 12 weeks. `parse()` handles it. Never rely on the prompt alone for format: make the code tolerant, and check.

### <font color='green'>Extending it: score version 4 on all 12 weeks</font>

> <font color='purple'>**Does the reusable version hold up every week?**</font>

```python
good = 0
for x in replies:
    d = parse(x["v4"])
    good += d["category"] == truth[x["week"]][1] and len(d["action"].split()) <= 20
print("v4 right category and action within 20 words:", good, "of 12")
```

**Output**

```
v4 right category and action within 20 words: 12 of 12
```

<p align="center"><img src="images/sp_01_versions.png" alt="Grouped bar chart of four prompt versions over 12 weeks: v1 has no agreed format; v2 has the right format 12 times but the right category only 2 times; v3 parses 12 times with the right category 6 times; v4 has both 12 of 12" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** What does this template print?

```python
tpl = "Top: {category} at {rate}%"
print(tpl.format(category="Dresses", rate=29.0))
```

**Options:**
- A) Top: {category} at {rate}%
- B) Top: Dresses at 29%
- C) An error, because 29.0 is a number
- D) Top: Dresses at 29.0%

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: `.format()` replaces the placeholders.
- **B)** Wrong: the float 29.0 keeps its ".0" when put into text.
- **C)** Wrong: `.format()` turns numbers into text by itself.
- **D)** Correct: each placeholder is filled by the matching name.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What did each change buy us?**</font>

### <font color='green'>Outcome</font>

| Version | One change from the last | Agreed format | Right category |
|:--|:--|:-:|:-:|
| v1 | (one line: "Summarise this week's returns data") | no format asked; 50 to 124 words | not asked |
| v2 | added role, rules and a 3-bullet format | 12 of 12 | 2 of 12 |
| v3 | Python calculates rates; reply in JSON | 0 of 12 raw, 12 of 12 with `parse()` | 6 of 12 |
| v4 | Python finds the fact; model writes only the action | 12 of 12 with `parse()` | **12 of 12** |

> <font color='green'>**Therefore,**</font> the tidy version 2 failed because structure fixes the shape of a reply but not its arithmetic. The model turned a count of 66 returns into "66%" for the wrong category. Moving every exact fact into Python, asking for JSON, and reading it with a tolerant `parse()` gave a reusable weekly function that was right in all 12 weeks.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "Not sure at all until I check". Version 2 had perfect format in 12 of 12 weeks and the right category in only 2.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Structuring a prompt | Give a role, explicit instructions with the measure named, constraints such as a word limit, and a format. |
| Iterating a prompt | Score every version against an answer key on several weeks, change one thing at a time, and let the failures tell you what to change. |
| Controlling output format | Ask for JSON with fixed keys, read it with `json.loads()`, and wrap it in a `parse()` that strips code fences. Check the format in code; don't trust the prompt alone. |
| A reusable prompt | A template with placeholders, filled by Python facts, inside a function you call every week. |
| **Practical value** | Four small, measured changes took the weekly update from "right 2 weeks in 12" to "right 12 in 12", with a reply a program can read. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
