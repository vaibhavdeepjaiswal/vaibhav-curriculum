# <font color='#1d4ed8'>Lecture Script: LLMs as an Analytical Co-Pilot: Synthesis and Reporting</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Turn 120 rows into findings the model can summarise | Use an LLM to synthesise findings into a clear summary | 24 |
| 2 | Ask the model for a summary and an email from the findings | Draft a report or narrative from analysis results | 30 |
| 3 | Check every number and every claim before trusting it | Apply a verify-before-you-trust habit to AI output | 30 |
| 4 | Build the summary that goes to the operations head | Produce a stakeholder-ready summary of a dataset | 24 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Every model reply in this lecture is a real reply from the open model Qwen2.5-1.5B-Instruct, run on a CPU and saved to `data/model_replies.json`, using the scripts `data/run_llm.py` and `data/run_llm2.py`. The four calls took about 12 minutes, so the lecture reads the saved replies. Nothing has been edited: the mistakes you will see are the model's own.

---

## <font color='blue'>Scenario</font>

SnapMart is a Blinkit-style grocery delivery company with five dark stores in Bengaluru. Every Monday, the analytics team sends the operations head a short summary of how the stores did.

| store | week | orders | avg_delivery_min | late_pct | revenue_rs |
|:--|:-:|:-:|:-:|:-:|:-:|
| Indiranagar | 1 | 518 | 10.8 | 8.0 | 199430 |
| Whitefield | 1 | 408 | 16.8 | 18.8 | 190944 |

> <font color="red">**🎯 Instructor Note**</font> Blinkit is only the setting. Don't say it uses this process or data. The 120 rows (24 weeks × 5 stores) in `data/snapmart_weekly.csv` are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

A new analyst pasted the whole sheet into an LLM and asked for "a 3-sentence summary for the operations head". The reply sounded confident and full of numbers. Nobody checked it before it went out.

The operations head acted on it and asked the Indiranagar and Koramangala store managers to "improve". The store that was actually getting worse was never mentioned as the problem.

> <font color='purple'>**How do we use an LLM to write the summary, without sending out claims nobody checked?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "An LLM summary contains 10 numbers. How many would you check before sending it to your manager?" Options: "None, it is an AI", "1 or 2 at random", "Only the surprising ones", "All of them". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already know the csv module, dictionaries, functions, JSON and calling an LLM from code. Each new tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | the csv module, a dictionary of facts | Python does the arithmetic |
| 2 | prompts built with f-strings, saved model replies | the model does the wording |
| 3 | `re.findall()`, `max()` with `key=` | check numbers and claims |
| 4 | an f-string template | numbers placed by code, never typed |

---

## <font color='blue'>How: From Rows to a Summary You Can Send</font>

```mermaid
flowchart LR
    A["Topic 1<br>Rows to facts"] --> B["Topic 2<br>Facts to draft"]
    B --> C["Topic 3<br>Verify the draft"]
    C --> D["Topic 4<br>Stakeholder summary"]
    D --> E["Closing<br>What to trust"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Turn 120 Rows into Findings the Model Can Summarise</font> `24 min`

> <font color='purple'>**What went wrong when the whole sheet was pasted in?**</font>

To **synthesise** means to pull many pieces of information into a few points that matter. An LLM is good at the wording of a summary. It is weak at arithmetic over 120 rows, so it tends to quote whichever rows it notices.

### <font color='green'>Example: what the model wrote from the raw rows</font>

> <font color='purple'>**Which numbers did it use?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask: "Will the summary use 24-week totals, or one week's numbers?"

```python
import csv, json
rows = list(csv.DictReader(open("snapmart_weekly.csv", encoding="utf-8")))
saved = json.load(open("model_replies.json", encoding="utf-8"))
print(len(rows), "rows")
print(saved["from_raw"][:300])
```

**Output**

```
120 rows
The operations head of a grocery delivery company noticed significant issues in their performance metrics across various stores over the past week. Specifically:

- **Store Indiranagar** had the highest number of orders at 557 but also reported the lowest average delivery time of 11.9 minutes.
- **S
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `model_replies.json` holds the saved replies. `from_raw` is the reply to "here are all 120 rows, write a 3-sentence summary".
- 557 and 11.9 are Indiranagar's **week 2** row. Every number it quotes for a store is one single row from week 1 or 2, near the top of the sheet, not a finding about 24 weeks.

### <font color='green'>Extending it: let Python compute the findings first</font>

> <font color='purple'>**Which numbers actually tell the story?**</font>

```python
def store_facts(a):
    f, l = a[:4], a[-4:]
    of, ol = sum(int(r["orders"]) for r in f), sum(int(r["orders"]) for r in l)
    return {"orders_24_weeks": sum(int(r["orders"]) for r in a),
            "order_growth_pct": round((ol - of) / of * 100, 1),
            "late_pct_first_4_weeks": round(sum(float(r["late_pct"]) for r in f) / 4, 1),
            "late_pct_last_4_weeks": round(sum(float(r["late_pct"]) for r in l) / 4, 1)}
stores = ["Indiranagar", "Koramangala", "HSR Layout", "Whitefield", "Jayanagar"]
facts = {s: store_facts([r for r in rows if r["store"] == s]) for s in stores}
```

```python
for s, v in facts.items():
    print(f"{s:<12} growth {v['order_growth_pct']:>5}%  late {v['late_pct_first_4_weeks']:>5}% -> {v['late_pct_last_4_weeks']}%")
print(saved["facts"] == facts)
```

**Output**

```
Indiranagar  growth  26.8%  late   7.3% -> 4.5%
Koramangala  growth  20.6%  late   9.2% -> 9.1%
HSR Layout   growth  30.0%  late  11.2% -> 11.2%
Whitefield   growth   5.1%  late  19.0% -> 25.6%
Jayanagar    growth  18.4%  late   4.6% -> 3.4%
True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Compare the first 4 weeks with the last 4 weeks of each store.
- **Line 5** Order growth: last-4-weeks orders minus first-4-weeks orders, as a percentage of the first.
- **Lines 6 and 7** Average late percentage in each window.
- **Line 9** One dictionary of facts per store. The last line confirms these are the exact facts the saved replies were given.
- The story is clear in Python's numbers: Whitefield is late on a quarter of orders and getting worse, with almost no growth.

<p align="center"><img src="images/report_01_late.png" alt="Dumbbell chart of late delivery percentage, first 4 weeks versus last 4 weeks, per store; Whitefield rises from 19.0% to 25.6% while the others stay between 3.4% and 11.2%" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
growth = {"A": 12.0, "B": 30.0, "C": 5.1}
print(min(growth, key=growth.get), max(growth.values()))
```

**Options:**
- A) A 30.0
- B) C 30.0
- C) B 30.0
- D) C 5.1

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: A has 12.0, which is not the smallest value.
- **B)** Correct: `min(growth, key=growth.get)` returns the key with the smallest value, C, and `max(growth.values())` returns the largest value, 30.0.
- **C)** Wrong: B has the largest value, not the smallest.
- **D)** Wrong: 5.1 is the minimum value; `max()` returns 30.0.

---

## <font color='blue'>Topic 2: Ask the Model for a Summary and an Email from the Findings</font> `30 min`

> <font color='purple'>**If the model gets correct facts, is its summary correct?**</font>

### <font color='green'>Example: the prompt built from the facts</font>

> <font color='purple'>**What exactly did the model receive?**</font>

```python
TASK = ("Write a 3-sentence summary for the operations head of a grocery delivery company. "
        "Name the store that needs attention and give the numbers that show why.")
prompt = TASK + "\nUse only the numbers in these facts. Do not calculate new numbers.\n\nFacts (JSON):\n" + json.dumps(facts, indent=1)
print(len(prompt), "characters")
print(prompt.splitlines()[1])
```

**Output**

```
947 characters
Use only the numbers in these facts. Do not calculate new numbers.
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** The facts go in as JSON, with one rule added: use only these numbers. The last line prints that rule.
- This prompt is 947 characters, against 4,103 for the raw rows alone, so it is also cheaper per call.

### <font color='green'>Extending it: the model's summary from the facts</font>

> <font color='purple'>**Read it slowly. Is every sentence true?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Let learners read it against the table above before you comment. Ask: "Which store does it pick, and is that right?"

```python
print(saved["from_facts"])
```

**Output**

```
The Indiranagar store has seen an impressive order growth of 26.8% over 24 weeks, with late orders peaking at 7.3% during the first four weeks but dropping to 4.5% in the last four weeks. This suggests a strong performance despite some initial delays. In contrast, the HSR Layout store shows slower growth at 30.0%, with late orders consistently high at 11.2% across all time periods. Jayanagar also demonstrates steady growth but faces higher late-order percentages compared to other stores. Overall, Indiranagar stands out as the most promising location among the five stores.
```

#### <font color='#c2410c'>Code Explanation</font>

- Every number is copied correctly from the facts. The **claims** are wrong:
  - "HSR Layout shows slower growth at 30.0%": 30.0% is the fastest growth of all five stores.
  - "Jayanagar faces higher late-order percentages": Jayanagar has the lowest, 3.4%.
  - Whitefield, the store that needs attention, is not mentioned at all.
- Correct numbers do not make a correct summary.

### <font color='green'>Extending it: a drafted email</font>

> <font color='purple'>**The model was also asked for a short email. How does it end?**</font>

```python
print(saved["email"][-120:])
print("tokens in email:", saved["email_tokens"], "| limit was 300")
```

**Output**

```
 Orders processed: 10,888; Order Growth %: 5.1%; Late Delivery % First 4 Weeks: 19.0%; Late Delivery % Last 4 Weeks: 25.
tokens in email: 300 | limit was 300
```

#### <font color='#c2410c'>Code Explanation</font>

- The email stops in the middle of "25.6%". It used all 300 tokens it was allowed, so it was **cut off**, with no bullet points, no action and no sign-off.
- With an API, check why the reply stopped (Claude reports `stop_reason == "max_tokens"`) before using it.

### <font color='purple'>Quiz 2</font>

**Question:** A drafted report used exactly its 300-token limit and ends with "Late Delivery % Last 4 Weeks: 25." What is the right next step?

**Options:**
- A) Send it, because the numbers so far are correct
- B) Delete the last line and send the rest
- C) Ask the model to make the report shorter
- D) Treat it as cut off: raise the limit or shorten the request, then check it again

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: the report has no ending, no action and an unfinished number.
- **B)** Wrong: it still lacks the parts that were never written.
- **C)** Wrong as the only step: it may still be cut off, and it still needs checking.
- **D)** Correct: hitting the limit exactly is the sign of a cut-off reply. Fix the cause, then verify the new draft.

---

## <font color='blue'>Topic 3: Check Every Number and Every Claim Before Trusting It</font> `30 min`

> <font color='purple'>**Can code catch some of these mistakes for us?**</font>

**Verify before you trust** means every number and every claim in AI output is checked against your own analysis before anyone else reads it. Code can check numbers. Some claims can be checked by code too; the rest need a person to read.

### <font color='green'>Example: check the numbers</font>

> <font color='purple'>**Which numbers in each reply are not in our facts?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> `re.findall()` returns every piece of text that matches a pattern. The pattern `\d[\d,]*\.?\d*` means "a digit, then digits or commas, then an optional decimal part".

```python
import re
def check_numbers(text, allowed):
    found = [float(n.replace(",", "")) for n in re.findall(r"\d[\d,]*\.?\d*", text)]
    return [n for n in found if n not in allowed]
fact_numbers = {float(x) for v in facts.values() for x in v.values()}
for k in ["from_raw", "from_facts"]:
    print(k, "-> numbers not in the facts:", check_numbers(saved[k], fact_numbers))
```

**Output**

```
from_raw -> numbers not in the facts: [557.0, 11.9, 654.0, 12.2, 448.0, 13.2, 408.0, 16.8, 5.0, 27.0]
from_facts -> numbers not in the facts: [24.0]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Find every number in the reply and turn it into a float.
- **Line 4** Keep only the numbers that are not among our computed facts.
- **Line 5** Every value from every store's facts, as one set.
- The raw-rows reply has 10 numbers that are not findings; they are week-1 rows or guesses. The facts-based reply has one, 24, which is "24 weeks", so it is fine.

### <font color='green'>Extending it: check the claims that code can check</font>

> <font color='purple'>**Does each reply name the right store, and does it call the fastest-growing store "slower"?**</font>

```python
worst = max(facts, key=lambda s: facts[s]["late_pct_last_4_weeks"])
fastest = max(facts, key=lambda s: facts[s]["order_growth_pct"])
print("worst late store:", worst, "| fastest growth:", fastest)
for k in ["from_raw", "from_facts"]:
    print(k, "| names", worst, ":", worst in saved[k], "| calls", fastest, "slower:", "slower growth" in saved[k])
```

**Output**

```
worst late store: Whitefield | fastest growth: HSR Layout
from_raw | names Whitefield : True | calls HSR Layout slower: False
from_facts | names Whitefield : False | calls HSR Layout slower: True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 and 2** Python decides which store is worst and which grew fastest, from the facts.
- The facts-based reply fails both checks.
- The raw-rows reply passes "names Whitefield", but only lists it fourth and blames Indiranagar and Koramangala. A name check can't see that; a person reading it can.

| Check | Done by | Catches |
|:--|:--|:--|
| Every number is in our facts | code | invented or row-level numbers |
| The key store is named | code | a missing headline |
| Each claim matches the facts | a person | wrong comparisons, wrong blame |
| The reply is complete | code (tokens or stop reason) | cut-off drafts |

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
facts_demo = {"X": {"late": 4.5, "growth": 26.8}}
text = "Late deliveries fell to 4.5% while orders grew 28.6%."
allowed = {v for d in facts_demo.values() for v in d.values()}
print([float(n) for n in re.findall(r"\d+\.\d", text) if float(n) not in allowed])
```

**Options:**
- A) [28.6]
- B) []
- C) [4.5]
- D) [4.5, 28.6]

**Correct Answer:** A

**Explanation:**
- **A)** Correct: 28.6 is not in the facts. The real growth was 26.8, with two digits swapped.
- **B)** Wrong: one number fails the check.
- **C)** Wrong: 4.5 is in the facts.
- **D)** Wrong: only numbers missing from the facts are kept.

---

## <font color='blue'>Topic 4: Build the Summary That Goes to the Operations Head</font> `24 min`

> <font color='purple'>**What if Python decides the headline, and the model only words it?**</font>

### <font color='green'>Example: the guided reply</font>

> <font color='purple'>**The model was given only Whitefield's findings and the ranges for the other stores. Is it right now?**</font>

**Predict before running: What will happen?**

```python
h = saved["headline"]
print(saved["guided"])
headline_numbers = {float(x) for v in h.values() for x in (v if isinstance(v, list) else [v]) if not isinstance(x, str)}
print("numbers not in the findings:", check_numbers(saved["guided"], headline_numbers))
```

**Output**

```
The operations head of a grocery delivery company has identified that their store in Whitefield is experiencing high late order rates at both the beginning and end of each quarter, with percentages of 19% and 25.6%, respectively. Additionally, there's an observed increase in order growth of 5.1% over the past four weeks compared to other stores, which have experienced ranges from 3.4% to 11.2%. To address this issue, it is recommended to focus on improving inventory management and optimizing delivery routes to reduce delays and enhance overall service quality.
numbers not in the findings: []
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `headline` holds the findings Python chose: the worst store, its numbers, and the other stores' ranges.
- **Line 3** Every number in the findings, including the numbers inside the two range lists.
- The number check passes and the right store is named. A careful read still finds two errors:
  - "3.4% to 11.2%" is the other stores' **late** range, given here as their **growth** range. The real growth range is 18.4% to 30.0%.
  - "each quarter" should be "the first and last 4 weeks".
- Every number is real, but one sits in the wrong sentence. Only reading catches that.

### <font color='green'>Extending it: numbers placed by code, wording checked by a person</font>

> <font color='purple'>**How do we make the numbers impossible to misplace?**</font>

```python
summary = (f"{h['store_needing_attention']} needs attention: late deliveries rose from {h['late_pct_first_4_weeks']}% "
           f"to {h['late_pct_last_4_weeks']}%, first 4 weeks to last 4, while the other stores stayed at "
           f"{h['other_stores_late_pct_range'][0]}% to {h['other_stores_late_pct_range'][1]}%. Orders grew only "
           f"{h['order_growth_pct']}%, against {h['other_stores_order_growth_range'][0]}% to {h['other_stores_order_growth_range'][1]}% elsewhere.")
print(summary)
print("numbers not in the findings:", check_numbers(summary, headline_numbers | {4.0}))
```

**Output**

```
Whitefield needs attention: late deliveries rose from 19.0% to 25.6%, first 4 weeks to last 4, while the other stores stayed at 3.4% to 11.2%. Orders grew only 5.1%, against 18.4% to 30.0% elsewhere.
numbers not in the findings: []
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 4** Every number comes from the findings dictionary through an f-string, so it can't be mistyped or moved to the wrong sentence.
- **Line 6** `{4.0}` allows the "4 weeks" in the text.
- The model's draft is still useful for wording and for the recommended action. The analyst reads the action, keeps or edits it, and adds it below these two sentences.

| Part of the summary | Who writes it | Who checks it |
|:--|:--|:--|
| Which store, which numbers | Python | the code checks above |
| The sentences around the numbers | Python template, or the model | the analyst, by reading |
| The recommended action | the model drafts | the analyst decides |

### <font color='purple'>Quiz 4</font>

**Question:** In a stakeholder summary built with an LLM, which part should Python decide rather than the model?

**Options:**
- A) The greeting and sign-off
- B) The tone of the email
- C) Which store needs attention, and the numbers that show it
- D) The length of each sentence

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: wording parts like these are where the model helps most.
- **B)** Wrong: tone is a wording choice, which a person reviews.
- **C)** Correct: the headline and its numbers come from the analysis. In this lecture, every wrong summary got exactly these wrong.
- **D)** Wrong: sentence length is a style choice.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What changes in the Monday summary?**</font>

### <font color='green'>Outcome</font>

| Approach | Right store named as the problem? | Numbers | Other problems |
|:--|:--|:--|:--|
| Paste 120 rows, ask for a summary | No: blamed Indiranagar and Koramangala | 10 not findings | week-1 numbers |
| Give computed facts, ask for a summary | No: Whitefield missing | all from facts | HSR's 30.0% called "slower" |
| Give facts, ask for an email | Not reached | all from facts | cut off at the 300-token limit |
| Python picks the headline, model words it | Yes | all from the findings | late range given as growth range |
| Python template with the checked numbers | Yes | all from the findings | none found |

> <font color='green'>**Therefore,**</font> the first summary sent the operations head to the wrong stores because nobody checked it. The model is useful for wording, but in every draft it got the headline or a comparison wrong at least once. Computing the findings in Python, placing the numbers with code, and reading every claim before sending gives a summary that says Whitefield needs attention: late deliveries rose from 19.0% to 25.6% while its orders grew only 5.1%.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "All of them". In this lecture, the most dangerous error, a right number in the wrong sentence, passed every automatic number check.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Synthesising findings with an LLM | Compute the findings in Python first; give the model facts, not raw rows. |
| Drafting a report from results | The model drafts quickly, but check that the draft is complete: a reply that uses its full token limit is cut off. |
| Verify before you trust | Check every number with code, check the headline with code, then read every claim against the facts. |
| A stakeholder-ready summary | Python decides the headline and places the numbers; the model helps with wording and the action; the analyst signs off. |
| **Practical value** | The Monday summary now names Whitefield as the problem, with numbers checked by code and claims checked by a person. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
