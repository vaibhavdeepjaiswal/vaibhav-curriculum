# <font color='#1d4ed8'>Lecture Script: Building an Agentic Automation: A Guided Project</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Write a one-page scope card before any code | Scope a small automation an agent can perform | 20 |
| 2 | Build the weekly sales check as a five-step LangGraph workflow | Assemble an agent or crew to complete it end to end | 34 |
| 3 | Run it on chosen test weeks and read every result | Test where it works and where it fails | 30 |
| 4 | Add a guard, re-test, and write the README | Present the working automation as a portfolio piece | 24 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> This is a build-along session: learners type each block with you. It reuses Lecture 44's LangGraph pattern. The model is local Qwen2.5-1.5B-Instruct; every output below is real. Learners can swap in their own CSV for the portfolio version.

---

## <font color='blue'>Scenario</font>

ValueBazaar is a DMart-style supermarket chain with six stores. Every Monday the regional manager opens a spreadsheet and hunts for stores whose sales dropped. We will automate that Monday check.

| week | store | sales_lakh | footfall | stockout_items |
|:--|:--|:-:|:-:|:-:|
| 2026-W41 | Thane | 41.77 | 12451 | 6 |

`valuebazaar_weekly.csv` holds eight weeks for six stores: sales in lakh rupees, shoppers counted at the door, and items out of stock.

> <font color="red">**🎯 Instructor Note**</font> DMart is only the setting. Don't say it uses this process or data. The six stores and eight weeks are invented for teaching, with two planted drops and one missing row.

---

## <font color='blue'>Problem Statement</font>

Most automation projects fail by growing: "flag drops" becomes "forecast sales" becomes "email every store". A small automation that is finished, tested and clearly explained is worth more in a portfolio than a large one that half works.

> <font color='purple'>**How do we scope, build, test and present one small automation in a single session?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Our automation will pass all its own checks. Will every report it writes be correct: yes or no?" Give learners 30 seconds to respond in chat. Reveal the answer in Topic 3.

---

## <font color='blue'>What We Will Use</font>

You have built workflows, crews and guardrails. Today you put them together into one project.

| Topic | Tools | Idea |
|:-:|:--|:--|
| 1 | a scope card (a Python dict) | decide what it does, what it doesn't, and how we know it worked |
| 2 | pandas, a local LLM, `StateGraph` | code for numbers, LLM for one sentence, code to check it |
| 3 | chosen test weeks, a results table | test normal, quiet, messy and edge weeks |
| 4 | a guard step, a README | fix the worst failure and say honestly what remains |

---

## <font color='blue'>How: From Idea to Portfolio Piece</font>

```mermaid
flowchart LR
    A["Topic 1<br>Scope"] --> B["Topic 2<br>Build"]
    B --> C["Topic 3<br>Test"]
    C --> D["Topic 4<br>Fix and present"]
    D --> E["Closing<br>Is it portfolio-ready?"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Write a One-Page Scope Card Before Any Code</font> `20 min`

> <font color='purple'>**What exactly will the automation do, and what will it not do?**</font>

### <font color='green'>Example: look at the data first</font>

```python
import re
import pandas as pd
sales = pd.read_csv("valuebazaar_weekly.csv")
print(sales.shape, sales["store"].nunique(), "stores |", sales["week"].min(), "to", sales["week"].max())
print(sales.head(3).to_string(index=False))
```

**Output**

```
(47, 5) 6 stores | 2026-W41 to 2026-W48
    week store  sales_lakh  footfall  stockout_items
2026-W41 Thane       41.77     12451               6
2026-W42 Thane       42.36     12281               5
2026-W43 Thane       40.29     12225               5
```

#### <font color='#c2410c'>Code Explanation</font>

- Six stores × eight weeks would be 48 rows. There are 47, so one store-week is missing. Good to know before we build anything.

### <font color='green'>Extending it: the scope card</font>

```python
scope = {"goal": "Every Monday, flag stores whose sales fell 15%+ below their last-4-week average, with a likely reason",
         "input": "valuebazaar_weekly.csv (week, store, sales, footfall, stockouts)",
         "output": "a short markdown report for the regional manager",
         "done_check": "every number in the report matches the data",
         "human_step": "the manager decides what to do; the automation only reports",
         "out_of_scope": "forecasting, pricing changes, emailing stores"}
for k, v in scope.items():
    print(f"{k:<13}: {v}")
```

**Output**

```
goal         : Every Monday, flag stores whose sales fell 15%+ below their last-4-week average, with a likely reason
input        : valuebazaar_weekly.csv (week, store, sales, footfall, stockouts)
output       : a short markdown report for the regional manager
done_check   : every number in the report matches the data
human_step   : the manager decides what to do; the automation only reports
out_of_scope : forecasting, pricing changes, emailing stores
```

#### <font color='#c2410c'>Code Explanation</font>

| Field | Why it matters |
|:--|:--|
| `goal` | one sentence with a number (15%) and a time window (4 weeks), so it can be tested |
| `done_check` | how we will know a report is right |
| `human_step` | the agent reports; a person acts. This keeps the risk low |
| `out_of_scope` | written down so the project doesn't grow |

- A good first automation reads data and writes a report. It doesn't send, buy, pay or delete anything.

### <font color='purple'>Quiz 1</font>

**Question:** A scope card must have four fields. What does this print?

```python
need = ["goal", "input", "output", "done_check"]
card = {"goal": "x", "input": "y", "output": "z"}
print([k for k in need if k not in card])
```

**Options:**
- A) []
- B) ['goal', 'input', 'output']
- C) ['done_check']
- D) done_check

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: one needed field is missing.
- **B)** Wrong: those three are present.
- **C)** Correct: only `done_check` is not in the card, and the result is a list.
- **D)** Wrong: a list comprehension returns a list, not a bare string.

---

## <font color='blue'>Topic 2: Build the Weekly Sales Check as a Five-Step LangGraph Workflow</font> `34 min`

> <font color='purple'>**Which steps need code, and which one needs the LLM?**</font>

| Step | Job | Done by |
|:--|:--|:--|
| compute | this week vs the last 4 weeks, per store | code |
| flag | keep stores down 15% or more | code |
| explain | one-sentence likely reason | LLM |
| verify | every number in the reason must come from the data | code |
| report | write the markdown | code |

### <font color='green'>Example: the model</font>

```python
from transformers import AutoTokenizer, AutoModelForCausalLM
tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")
model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")
def llm(prompt, n=90):
    enc = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True, return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=n, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()
print("ready")
```

**Output**

```
ready
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 6** `do_sample=False` gives the same reply every run, which makes testing possible.

### <font color='green'>Extending it: compute (code)</font>

```python
def compute(state):
    wk, weeks = state["week"], sorted(sales["week"].unique())
    prev = weeks[weeks.index(wk) - 4:weeks.index(wk)]
    base = sales[sales["week"].isin(prev)].groupby("store")[["sales_lakh", "footfall", "stockout_items"]].mean()
    now = sales[sales["week"] == wk].set_index("store")[["sales_lakh", "footfall", "stockout_items"]]
    missing = sorted(set(base.index) - set(now.index))
    t = now.join(base, rsuffix="_avg")
    t["change_pct"] = ((t["sales_lakh"] / t["sales_lakh_avg"] - 1) * 100).round(1)
    return {"table": t.round(1), "missing": missing}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** The four weeks before the chosen week.
- **Line 4** Each store's 4-week average.
- **Line 6** Stores that had history but no row this week. We report them; we don't guess.
- **Line 8** Change against the average, in %. It is worked out before rounding, so by-hand sums with the rounded table can differ by a few tenths.

### <font color='green'>Extending it: flag (code) and explain (LLM)</font>

```python
def flag(state):
    t = state["table"]
    rows = t[t["change_pct"] <= -15]
    facts = [f"{s}: sales {r.sales_lakh} lakh vs {r.sales_lakh_avg} average ({r.change_pct}%), footfall {int(r.footfall)} vs {int(r.footfall_avg)}, stockouts {int(r.stockout_items)} vs {r.stockout_items_avg}"
             for s, r in rows.iterrows()]
    return {"flags": facts}
def explain(state):
    notes = [llm("In one sentence, give the most likely reason for this sales drop using only these numbers. Do not invent causes.\n" + f, 60) for f in state["flags"]]
    return {"notes": notes}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** The 15% rule from the scope card, in code.
- **Line 4** Each flag becomes one line of facts. The LLM sees only these facts.
- **Line 8** The LLM's only job: one sentence of likely reason.

### <font color='green'>Extending it: verify (code) and report (code)</font>

```python
def verify(state):
    allowed = set(re.findall(r"\d+(?:\.\d+)?", " ".join(state["flags"])))
    extra = [n for note in state["notes"] for n in re.findall(r"\d+(?:\.\d+)?", note) if n not in allowed]
    return {"unverified_numbers": extra}
def report(state):
    lines = [f"# ValueBazaar weekly check: {state['week']}", ""]
    lines += [f"- **Flag:** {f}\n  - Likely reason: {n}" for f, n in zip(state["flags"], state["notes"])] or ["- No store fell 15% or more below its 4-week average."]
    lines += [f"- **Data missing for:** {', '.join(state['missing'])}"] if state["missing"] else []
    lines += [f"- **Check needed:** numbers not found in the data: {state['unverified_numbers']}"] if state["unverified_numbers"] else []
    return {"report": "\n".join(lines)}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2 and 3** The scope card's `done_check`: any number in the LLM's reason that isn't in the facts is listed.
- **Line 7** If nothing was flagged, the report says so in plain words.
- **Lines 8 and 9** Missing data and unverified numbers are shown to the manager, never hidden.

### <font color='green'>Extending it: the state and the chain</font>

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
class Run(TypedDict, total=False):
    week: str; table: object; missing: list; flags: list; notes: list; unverified_numbers: list; report: str
```

#### <font color='#c2410c'>Code Explanation</font>

- The state lists every key a step reads or writes, as in Lecture 44.

```python
g = StateGraph(Run)
steps = [("compute", compute), ("flag", flag), ("explain", explain), ("verify", verify), ("report", report)]
for name, fn in steps:
    g.add_node(name, fn)
for a, b in zip([START] + [s for s, _ in steps], [s for s, _ in steps] + [END]):
    g.add_edge(a, b)
app = g.compile()
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** The five steps, in order. Swapping one step later means changing one item in this list.
- **Lines 5 and 6** START → compute → flag → explain → verify → report → END.

### <font color='green'>Extending it: run it for the latest week</font>

**Predict before running: What will happen?**

```python
out = app.invoke({"week": "2026-W48"})
print(out["report"])
```

**Output**

```
# ValueBazaar weekly check: 2026-W48

- **Flag:** Nashik: sales 23.4 lakh vs 30.4 average (-23.2%), footfall 8899 vs 9200, stockouts 19 vs 4.0
  - Likely reason: The significant decrease in both sales and footfall suggests that there may be an issue with product availability or customer demand affecting inventory levels.
```

#### <font color='#c2410c'>Code Explanation</font>

- Nashik is down 23.2%. The clearest fact is stockouts: 19 items against a usual 4. Footfall fell only about 3%.
- The reason mentions "product availability", which fits, but calls the footfall fall "significant", which it isn't.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
t = pd.DataFrame({"now": [23.4, 41.0], "avg": [30.7, 39.8]}, index=["Nashik", "Surat"])
print(((t["now"] / t["avg"] - 1) * 100).round(1).tolist())
```

**Options:**
- A) [-23.8, 3.0]
- B) [23.8, -3.0]
- C) [-7.3, 1.2]
- D) [0.76, 1.03]

**Correct Answer:** A

**Explanation:**
- **A)** Correct: 23.4 ÷ 30.7 = 0.762, so −23.8%; 41.0 ÷ 39.8 = 1.030, so +3.0%.
- **B)** Wrong: the signs are reversed.
- **C)** Wrong: those are the differences in lakh, not percentages.
- **D)** Wrong: those are the ratios, before subtracting 1 and multiplying by 100.

---

## <font color='blue'>Topic 3: Run It on Chosen Test Weeks and Read Every Result</font> `30 min`

> <font color='purple'>**Which weeks will show whether it works, and where it fails?**</font>

| Test week | Why chosen |
|:--|:--|
| 2026-W46 | a quiet week: nothing should be flagged |
| 2026-W47 | a messy week: one store's row is missing |
| 2026-W48 | a real drop |
| 2026-W43 | an edge case: only 2 earlier weeks exist |

### <font color='green'>Example: three test weeks</font>

**Predict before running: What will happen?**

```python
results = []
for wk in ["2026-W46", "2026-W47", "2026-W48"]:
    o = app.invoke({"week": wk})
    results.append({"week": wk, "flags": len(o["flags"]), "missing": o["missing"], "unverified": o["unverified_numbers"]})
    print(o["report"] + "\n")
```

**Output**

```
# ValueBazaar weekly check: 2026-W46

- No store fell 15% or more below its 4-week average.

# ValueBazaar weekly check: 2026-W47

- **Flag:** Surat: sales 33.2 lakh vs 40.1 average (-17.1%), footfall 9091 vs 12086, stockouts 4 vs 4.2
  - Likely reason: The sales decrease is primarily due to a significant reduction in both foot traffic and inventory levels compared to previous averages.
- **Data missing for:** Indore

# ValueBazaar weekly check: 2026-W48

- **Flag:** Nashik: sales 23.4 lakh vs 30.4 average (-23.2%), footfall 8899 vs 9200, stockouts 19 vs 4.0
  - Likely reason: The significant decrease in both sales and footfall suggests that there may be an issue with product availability or customer demand affecting inventory levels.
```

#### <font color='#c2410c'>Code Explanation</font>

- **W46:** nothing flagged, as expected.
- **W47:** Surat is flagged and Indore's missing row is reported. Footfall fell 25%, so fewer shoppers is a fair reason. But "inventory levels" is **wrong**: stockouts were 4, the same as usual.

### <font color='green'>Extending it: the results table</font>

```python
print(pd.DataFrame(results).to_string(index=False))
```

**Output**

```
    week  flags  missing unverified
2026-W46      0       []         []
2026-W47      1 [Indore]         []
2026-W48      1       []         []
```

#### <font color='#c2410c'>Code Explanation</font>

- The verify step found no invented numbers in any week, so every report "passed".
- Yet the W47 reason states a false cause. Our check looks at numbers, not claims.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no. Every report passed its own check, and one still contains a wrong reason. A check only catches what it was written to catch.

### <font color='green'>Extending it: the edge case</font>

**Predict before running: What will happen?**

```python
o = app.invoke({"week": "2026-W43"})
print(o["report"])
print(o["table"][["sales_lakh", "sales_lakh_avg", "change_pct"]].head(3))
```

**Output**

```
# ValueBazaar weekly check: 2026-W43

- No store fell 15% or more below its 4-week average.
          sales_lakh  sales_lakh_avg  change_pct
store                                           
Thane           40.3             NaN         NaN
Nashik          31.7             NaN         NaN
Vadodara        34.9             NaN         NaN
```

#### <font color='#c2410c'>Code Explanation</font>

- No crash, and a confident "no store fell". But there was no average to compare with: every change is `NaN`, and `NaN <= -15` is False.
- This is the worst kind of failure: a **silent wrong answer**. A crash would at least have been noticed.

| Test | Works? | What we learned |
|:--|:-:|:--|
| Quiet week | yes | no false flags |
| Missing row | yes | Indore reported, not guessed |
| Real drop | yes | right store, right numbers |
| LLM reason | partly | W47 reason claims a stock problem that isn't there |
| Too little history | **no** | silently says "no store fell" |

### <font color='purple'>Quiz 3</font>

**Question:** Why did W43 have no average? What does this print?

```python
weeks = ["W41", "W42", "W43", "W44", "W45"]
i = weeks.index("W43")
print(weeks[i - 4:i], weeks[max(0, i - 4):i])
```

**Options:**
- A) ['W41', 'W42'] ['W41', 'W42']
- B) [] []
- C) ['W44', 'W45'] ['W41', 'W42']
- D) [] ['W41', 'W42']

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: `i - 4` is −2, which counts from the end of the list.
- **B)** Wrong: `max(0, i - 4)` starts at 0, so the second slice has two weeks.
- **C)** Wrong: `weeks[-2:2]` is empty, because position −2 is after position 2.
- **D)** Correct: the first slice is empty, which is what `compute` did; the second gives the 2 weeks that exist.

---

## <font color='blue'>Topic 4: Add a Guard, Re-Test, and Write the README</font> `24 min`

> <font color='purple'>**How do we fix the worst failure and present the rest honestly?**</font>

### <font color='green'>Example: a guard on the compute step</font>

```python
def compute2(state):
    weeks = sorted(sales["week"].unique())
    if weeks.index(state["week"]) < 4:
        raise ValueError(f"{state['week']} has only {weeks.index(state['week'])} earlier weeks; 4 are needed")
    return compute(state)
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3 and 4** Too little history now stops the run with a clear message, instead of a confident wrong report.
- **Line 5** Otherwise the old step runs unchanged.

### <font color='green'>Extending it: swap one step and re-test</font>

```python
g2 = StateGraph(Run)
steps2 = [("compute", compute2)] + steps[1:]
for name, fn in steps2:
    g2.add_node(name, fn)
for a, b in zip([START] + [s for s, _ in steps2], [s for s, _ in steps2] + [END]):
    g2.add_edge(a, b)
app2 = g2.compile()
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Only the first step changes; the other four are reused.

**Predict before running: What will happen?**

```python
for wk in ["2026-W43", "2026-W46"]:
    try:
        print(wk, "->", app2.invoke({"week": wk})["report"].splitlines()[-1])
    except ValueError as e:
        print(wk, "-> stopped:", e)
results.append({"week": "2026-W43", "flags": "-", "missing": "-", "unverified": "stopped: too few weeks"})
```

**Output**

```
2026-W43 -> stopped: 2026-W43 has only 2 earlier weeks; 4 are needed
2026-W46 -> - No store fell 15% or more below its 4-week average.
```

#### <font color='#c2410c'>Code Explanation</font>

- The edge case now stops loudly, and the normal week still works. Always re-test a passing case after a fix.
- **Line 6** The new test goes into the results table for the README.

### <font color='green'>Extending it: the README</font>

```python
import os
os.makedirs("output", exist_ok=True)
readme = ["# ValueBazaar weekly sales check (agentic automation)", "", "**Problem:** " + scope["goal"] + ".", "",
          "**Design:** compute (code) -> flag (code) -> explain (LLM) -> verify (code) -> report (code), built with LangGraph.", "",
          "**Tests:**", "", pd.DataFrame(results).to_markdown(index=False), "",
          "**Known limits:** needs 4 earlier weeks; the LLM reason is a suggestion, not a cause; missing stores are reported, not filled.", "",
          "**Human step:** " + scope["human_step"] + "."]
open("output/README.md", "w", encoding="utf-8").write("\n".join(readme))
print(open("output/README.md", encoding="utf-8").read())
```

**Output**

```
# ValueBazaar weekly sales check (agentic automation)

**Problem:** Every Monday, flag stores whose sales fell 15%+ below their last-4-week average, with a likely reason.

**Design:** compute (code) -> flag (code) -> explain (LLM) -> verify (code) -> report (code), built with LangGraph.

**Tests:**

| week     | flags   | missing    | unverified             |
|:---------|:--------|:-----------|:-----------------------|
| 2026-W46 | 0       | []         | []                     |
| 2026-W47 | 1       | ['Indore'] | []                     |
| 2026-W48 | 1       | []         | []                     |
| 2026-W43 | -       | -          | stopped: too few weeks |

**Known limits:** needs 4 earlier weeks; the LLM reason is a suggestion, not a cause; missing stores are reported, not filled.

**Human step:** the manager decides what to do; the automation only reports.
```

#### <font color='#c2410c'>Code Explanation</font>

- The README is built from the scope card and the real test results, so it can't drift from what the code does.
- **Line 6** "Known limits" is what makes a portfolio piece believable. A reviewer trusts a project that says where it fails.

| README part | What a reader learns |
|:--|:--|
| Problem | what it is for, in one sentence |
| Design | which steps are code and which use an LLM |
| Tests | the weeks tried and what happened |
| Known limits | where not to trust it |
| Human step | who stays in charge |

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
parts = ["Problem", "Design", "Tests", "Known limits", "Human step"]
print(len(parts), parts.index("Tests") + 1)
```

**Options:**
- A) 5 2
- B) 5 3
- C) 4 3
- D) 5 4

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: "Tests" is at index 2, and we add 1.
- **B)** Correct: 5 parts, and "Tests" is the 3rd.
- **C)** Wrong: "Known limits" is one item, so there are 5.
- **D)** Wrong: index 2 + 1 is 3.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**Is it portfolio-ready?**</font>

### <font color='green'>Outcome</font>

| Check | Result |
|:--|:--|
| Scoped | one goal, one input, one report; a person acts |
| Built | five LangGraph steps; only one uses the LLM |
| Works | quiet week, missing row and real drop all handled |
| Fails | the LLM reason can state a false cause (W47) |
| Fixed | too little history now stops loudly instead of reporting "no drop" |
| Presented | README with design, tests and known limits |

> <font color='green'>**Therefore,**</font> a small, clearly scoped automation could be built, tested and written up in one session. Testing chosen weeks found two failures that a single happy-path run would have hidden: a silent wrong answer, which we fixed, and a wrong LLM reason, which we kept as a known limit. The finished piece is honest about both, and that is what makes it worth showing.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Scoping a small automation | A scope card with goal, input, output, done-check, human step and out-of-scope list. |
| Assembling it end to end | Code for numbers, the LLM for one sentence, code to check it, chained in LangGraph. |
| Testing where it works and fails | Pick quiet, messy, real and edge cases; read every output, not just the check. |
| Presenting it as a portfolio piece | A README built from the scope card and real test results, with known limits. |
| **Practical value** | You can turn one weekly chore into a tested, documented automation to show employers. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
