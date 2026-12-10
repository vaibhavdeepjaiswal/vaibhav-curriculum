# <font color='#1d4ed8'>Lecture Script: Collaborative Analysis: Partnering with an LLM on a Data Task</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Ask the model for an analysis plan, then improve it | Use an LLM as a partner to plan an analysis | 22 |
| 2 | Debug a Python error with the model, in two rounds | Get help writing and debugging SQL or Python with an LLM | 30 |
| 3 | Review the model's SQL and Python before trusting it | Critically review AI-suggested code before running it | 32 |
| 4 | Finish the analysis and cross-check the answer | Complete a small analysis with the LLM as a co-pilot | 24 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Every model reply here is a real reply from the open model Qwen2.5-1.5B-Instruct, saved to `data/model_replies.json` by `data/run_llm.py` (first round) and `data/run_llm2.py` (second round, with our feedback). Nothing has been edited. A larger model such as Claude makes fewer of these mistakes, but the review habit in this lecture is the same for any model. SQL runs in SQLite through Python's built-in `sqlite3` module, so nothing needs installing.

---

## <font color='blue'>Scenario</font>

TeaTrail is a Chaayos-style chain of chai cafés with four outlets in Delhi NCR. Its Cyber Hub outlet, surrounded by offices, gives a ₹15 discount on weekday mornings to win the office crowd.

| order_id | outlet | day | hour | item | qty | unit_price | unit_cost |
|:--|:--|:--|:-:|:--|:-:|:-:|:-:|
| TT9001 | Connaught Place | Fri | 18 | Ginger lemon tea | 4 | 90 | 25 |

> <font color="red">**🎯 Instructor Note**</font> Chaayos is only the setting. Don't say it uses this process or data. The 120 orders in `data/teatrail_orders.csv` are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

The finance lead asks: "Is the Cyber Hub discount eating into its weekday-morning profit margin, compared with the other outlets?"

The analyst decides to work with an LLM as a co-pilot: let it plan, write SQL and help debug, while the analyst checks every step. The question is how much of its help can be trusted as it is.

> <font color='purple'>**How do we get real help from an LLM on a data task without letting its mistakes into the answer?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "An LLM writes you a SQL query. What do you do first?" Options: "Run it", "Read it line by line", "Ask the LLM if it is correct", "Send it to finance". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already know the csv module, dictionaries, `try`/`except` and reading saved model replies. Each new tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | the model's plan, a worked check | the plan is a draft, not an order |
| 2 | `exec()` on the model's code, an error message as feedback | debug in rounds |
| 3 | `sqlite3`, a review checklist | read before you run |
| 4 | a SQL query, a csv-module cross-check | two methods, one answer |

---

## <font color='blue'>How: From Question to Checked Answer</font>

```mermaid
flowchart LR
    A["Topic 1<br>Plan with the model"] --> B["Topic 2<br>Debug with the model"]
    B --> C["Topic 3<br>Review its code"]
    C --> D["Topic 4<br>Finish and cross-check"]
    D --> E["Closing<br>Who does what"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Ask the Model for an Analysis Plan, Then Improve It</font> `22 min`

> <font color='purple'>**Can the model help us decide the steps before we write any code?**</font>

A **co-pilot** is a partner who suggests, while you stay in charge of every decision. The model was given the table's columns, the question and the margin formula, and asked for the steps in 4 short points, with no code.

### <font color='green'>Example: the model's plan</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask: "Will it follow '4 short points'?"

```python
import json, re
saved = json.load(open("model_replies.json", encoding="utf-8"))
steps = [l.strip() for l in saved["plan"].splitlines() if re.match(r"\d\.", l)]
print(len(steps), "steps:")
for s in steps: print(" ", s)
print([l.strip() for l in saved["plan"].splitlines() if "total_qty" in l][0])
```

**Output**

```
5 steps:
  1. **Filter Orders for Weekday Mornings**:
  2. **Calculate Total Revenue**:
  3. **Calculate Total Cost**:
  4. **Compute Profit Margin**:
  5. **Compare with Other Outlets**:
- Calculate the total profit using the formula `total_profit = total_qty * (unit_price - unit_cost)` where `total_qty` is the sum of quantities across all orders.
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Keep the lines that start with a number and a full stop: the plan's steps.
- **Line 6** Find the line that explains how total profit is worked out.
- The outline is good: filter, revenue, cost, margin, compare. It gave 5 steps, not 4, which is harmless.
- The formula is wrong: it adds up all quantities first, then multiplies by one price. Each order has its own price and cost, so profit must be worked out **per order**, then added up.

| Step | Model's plan | Analyst's edit |
|:--|:--|:--|
| Filter | Weekday mornings | Keep: Mon to Fri, hour < 11 |
| Revenue | Sum of revenue | Keep: sum of qty × unit_price, per order |
| Profit | total_qty × (price − cost) | Fix: sum of qty × (unit_price − unit_cost), per order |
| Margin | profit / revenue | Keep, per outlet, as a percentage |
| Compare | Cyber Hub vs others | Keep, and note how many orders each outlet has |

### <font color='purple'>Quiz 1</font>

**Question:** Two orders: 2 cups at ₹60 and 1 cup at ₹90. What does this print?

```python
qty, price = [2, 1], [60, 90]
print(sum(qty) * sum(price), sum(q * p for q, p in zip(qty, price)))
```

**Options:**
- A) 210 210
- B) 450 450
- C) 450 210
- D) 150 210

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: adding first and multiplying after gives 3 × 150 = 450, not 210.
- **B)** Wrong: per-order revenue is 2 × 60 + 1 × 90 = 210.
- **C)** Correct: 450 is the "sum first" mistake from the plan; 210 is the true revenue.
- **D)** Wrong: 150 is the sum of prices, before multiplying by the 3 cups.

---

## <font color='blue'>Topic 2: Debug a Python Error with the Model, in Two Rounds</font> `30 min`

> <font color='purple'>**When our code fails, can the model fix it?**</font>

### <font color='green'>Example: the bug</font>

**Predict before running: What will happen?**

```python
import csv
rows = list(csv.DictReader(open("teatrail_orders.csv", encoding="utf-8")))
try:
    rev = sum(r["qty"] * r["unit_price"] for r in rows)
except TypeError as e:
    print("TypeError:", e)
```

**Output**

```
TypeError: can't multiply sequence by non-int of type 'str'
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `csv.DictReader` gives every value as a string, so `"3" * "60"` is string times string, which Python can't do.

### <font color='green'>Extending it: the model's first fix</font>

> <font color='purple'>**The model was given the code and the error. Does its fix run?**</font>

```python
def code_in(reply, lang):
    fence = "`" * 3
    return reply.split(fence + lang)[1].split(fence)[0]
print(code_in(saved["debug"], "python").strip().splitlines()[4:6])
try:
    exec(code_in(saved["debug"], "python"), {})
except ValueError as e:
    print("ValueError:", e)
```

**Output**

```
['    reader = csv.DictReader(file)', '    rows = [dict((k, int(v)) for k, v in row.items()) for row in reader]']
ValueError: invalid literal for int() with base 10: 'TT9001'
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** `code_in()` takes the code out of the model's fenced reply.
- **Line 4** The key line of its fix: `int(v)` for **every** value in every row.
- **Line 6** `exec()` runs a string as Python code. We run the model's code only after reading it, and only because it only reads a file.
- `order_id` is "TT9001", which is not a number, so the fix fails. Its explanation was also wrong: it said `r` is a string, but `r` is a dictionary.

### <font color='green'>Extending it: round two, with feedback</font>

> <font color='purple'>**We told the model the new error and which columns are numbers. Is the second fix right?**</font>

> <font color="red">**🎯 Instructor Note**</font> The feedback was: "Your fix fails: ValueError ... 'TT9001'. Only qty and unit_price are numbers. Give the smallest fix to the original 4 lines." Point out that good feedback names the error and the fact the model got wrong.

```python
print(code_in(saved["debug_2"], "python").strip().splitlines()[-2])
exec(code_in(saved["debug_2"], "python"), {})
```

**Output**

```
rev = sum(int(r['qty']) * int(r['unit_price']) for r in rows)
23290
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** The second fix converts only the two number columns, at the point of use.
- **Line 2** It runs: total revenue across all 120 orders is ₹23,290.

### <font color='purple'>Quiz 2</font>

**Question:** The model's first fix failed with a new error. What makes the best follow-up message?

**Options:**
- A) The new error, plus the fact it got wrong: only qty and unit_price are numbers
- B) "That didn't work, try again"
- C) The original code again, with no other text
- D) "Are you sure?"

**Correct Answer:** A

**Explanation:**
- **A)** Correct: naming the error and the missing fact led to a working fix in round two.
- **B)** Wrong: the model doesn't learn what went wrong, so it may repeat the mistake.
- **C)** Wrong: the same input tends to give the same answer.
- **D)** Wrong: this asks for confidence, not a correction.

---

## <font color='blue'>Topic 3: Review the Model's SQL and Python Before Trusting It</font> `32 min`

> <font color='purple'>**What should we look for when we read AI-written code?**</font>

Running unread code is risky: it can fail, give a wrong answer that looks right, or change data. **Review** means reading it against a checklist first.

| Check | Question to ask |
|:--|:--|
| Tools | Does it use only the tools we asked for, and that exist in our system? |
| Names | Do the column names and values match the data exactly? |
| Filter | Does it keep exactly the rows the question is about? |
| Formula | Is the arithmetic the one we defined, per order, then summed? |
| Safety | Does it only read, or could it change or delete data? |

### <font color='green'>Example: load the orders into SQLite</font>

```python
import sqlite3
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE orders(order_id TEXT, outlet TEXT, day TEXT, hour INTEGER, item TEXT, "
            "qty INTEGER, unit_price INTEGER, unit_cost INTEGER)")
con.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?,?,?)", [tuple(r.values()) for r in rows])
print(con.execute("SELECT COUNT(*), typeof(qty) FROM orders").fetchone())
```

**Output**

```
(120, 'integer')
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `":memory:"` makes a temporary database in memory, so nothing on disk can be changed.
- **Line 5** Insert all 120 rows. Each `?` is filled with one value from the row.
- **Line 6** SQLite stored `qty` as an integer, because the column was declared INTEGER.

### <font color='green'>Extending it: review and run the model's SQL</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Show `saved["sql"]` on screen first and let learners apply the checklist before running. The first query uses `EXTRACT(HOUR FROM hour)`, `EXTRACT(DAYOFWEEK FROM day)` and divides quantities, not profit. In round two, we told it SQLite has no EXTRACT and gave it the exact WHERE clause.

```python
for k in ["sql", "sql_2"]:
    sql = code_in(saved[k], "sql")
    print(k, "| uses EXTRACT:", "EXTRACT" in sql, "| has WHERE day IN:", "day IN" in sql)
    try:
        con.execute(sql)
    except sqlite3.OperationalError as e:
        print("   OperationalError:", e)
```

**Output**

```
sql | uses EXTRACT: True | has WHERE day IN: False
   OperationalError: near "FROM": syntax error
sql_2 | uses EXTRACT: True | has WHERE day IN: True
   OperationalError: near "FROM": syntax error
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Two quick text checks from the review: does it use a function SQLite lacks, and does it filter the days correctly?
- Round two added our `WHERE` clause but kept `EXTRACT` inside the calculation, so it still fails. Feedback helped with one fault, not both.
- `sqlite3.OperationalError` is the error SQLite raises for SQL it can't run.

### <font color='green'>Extending it: review the model's Python without running it</font>

> <font color='purple'>**We asked for "only the csv module". What did it write?**</font>

```python
py = code_in(saved["python"], "python")
print("imports pandas:", "import pandas" in py, "| filters 'Monday':", "'Monday'" in py)
print("days in the data:", sorted({r["day"] for r in rows}))
```

**Output**

```
imports pandas: True | filters 'Monday': True
days in the data: ['Fri', 'Mon', 'Sat', 'Sun', 'Thu', 'Tue', 'Wed']
```

#### <font color='#c2410c'>Code Explanation</font>

- It broke the instruction by using pandas, a library we have not met yet.
- It filters on "Monday", but the data says "Mon", so the filter would keep no rows at all. Reading the code found this without running it.

### <font color='purple'>Quiz 3</font>

**Question:** In SQLite, what does this query return?

```python
print(con.execute("SELECT 7 / 2, 7 * 100.0 / 2").fetchone())
```

**Options:**
- A) (3.5, 350.0)
- B) (3.5, 350)
- C) (3, 350)
- D) (3, 350.0)

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: in SQLite, an integer divided by an integer drops the decimal part, so 7 / 2 is 3.
- **B)** Wrong: same reason for the first value.
- **C)** Wrong: `100.0` makes the second calculation a decimal, so it is 350.0.
- **D)** Correct: this is why a margin written as `SUM(profit) / SUM(revenue)` returns 0 in SQLite. Multiply by `100.0` first.

---

## <font color='blue'>Topic 4: Finish the Analysis and Cross-Check the Answer</font> `24 min`

> <font color='purple'>**What does the corrected query say, and can we trust it?**</font>

### <font color='green'>Example: the analyst's query</font>

The analyst keeps the model's useful parts (the `WHERE` clause, `* 100.0`, `GROUP BY outlet`) and writes the rest from the plan.

**Predict before running: What will happen?**

```python
query = """
SELECT outlet, COUNT(*) AS orders,
       ROUND(SUM(qty * (unit_price - unit_cost)) * 100.0 / SUM(qty * unit_price), 1) AS margin_pct
FROM orders
WHERE day IN ('Mon', 'Tue', 'Wed', 'Thu', 'Fri') AND hour < 11
GROUP BY outlet ORDER BY margin_pct"""
for row in con.execute(query): print(row)
```

**Output**

```
('Cyber Hub', 11, 54.6)
('Noida Sec 18', 10, 62.0)
('Saket', 8, 63.2)
('Connaught Place', 10, 65.2)
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Profit and revenue are worked out per order, then summed; `* 100.0` avoids integer division.
- **Line 5** The filter from the plan: Monday to Friday, before 11 am.
- **Line 2** `COUNT(*)` shows how many orders each margin is based on.

### <font color='green'>Extending it: cross-check with a second method</font>

> <font color='purple'>**Does plain Python, with no SQL, give the same numbers?**</font>

```python
prof, rev = {}, {}
for r in rows:
    if r["day"] in ("Mon", "Tue", "Wed", "Thu", "Fri") and int(r["hour"]) < 11:
        q, p, c = int(r["qty"]), int(r["unit_price"]), int(r["unit_cost"])
        prof[r["outlet"]] = prof.get(r["outlet"], 0) + q * (p - c)
        rev[r["outlet"]] = rev.get(r["outlet"], 0) + q * p
check = {o: round(prof[o] * 100 / rev[o], 1) for o in prof}
print(check)
print(all(check[o] == m for o, n, m in con.execute(query)))
```

**Output**

```
{'Connaught Place': 65.2, 'Noida Sec 18': 62.0, 'Saket': 63.2, 'Cyber Hub': 54.6}
True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3 to 6** The same filter and formula, written in a different way with the csv module.
- **Line 9** `True`: every outlet's margin matches the SQL result.

<p align="center"><img src="images/copilot_01_margin.png" alt="Bar chart of weekday-morning profit margin: Cyber Hub 54.6% from 11 orders, Noida Sec 18 62.0%, Saket 63.2%, Connaught Place 65.2%" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
orders = {"Cyber Hub": 11, "Saket": 8}
print(sum(orders.values()), min(orders, key=orders.get))
```

**Options:**
- A) 19 Cyber Hub
- B) 19 Saket
- C) 2 Saket
- D) 8 Saket

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: Cyber Hub has more orders, not fewer.
- **B)** Correct: 11 + 8 = 19, and Saket has the fewest orders.
- **C)** Wrong: 2 is the number of keys, from `len()`, not the sum of the values.
- **D)** Wrong: 8 is the smallest value; `sum()` adds both values.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What do we tell the finance lead, and how much did the co-pilot help?**</font>

### <font color='green'>Outcome</font>

| Task | Model's first attempt | After review |
|:--|:--|:--|
| Plan | Good outline; wrong profit formula | Formula fixed to per-order |
| Debug fix | Converted every column; failed on 'TT9001' | Round two converted only qty and unit_price; ran correctly |
| SQL | Used EXTRACT, which SQLite lacks; wrong formula | Round two still failed; the analyst finished it |
| Python | Used pandas against the instruction; filtered "Monday" | Not used; the analyst wrote a csv-module check |
| Answer | | Cyber Hub 54.6% vs 62.0% to 65.2%; SQL and Python agree |

> <font color='green'>**Therefore,**</font> the finance lead's question has a checked answer: on weekday mornings, Cyber Hub's profit margin is 54.6%, which is 7.4 to 10.6 points below the other outlets, consistent with the ₹15 discount. The co-pilot gave a usable plan outline, a working debug fix after one round of feedback and useful pieces of SQL. Every piece of its code needed review, and none of it would have produced the right answer if run as it was. The margins rest on 8 to 11 orders per outlet, so the analyst should repeat the check on a full month's orders before the discount is changed.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "Read it line by line". Every query and script the model wrote today had at least one fault that reading could catch.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Planning with an LLM | Ask for steps, not code; keep the outline and check each formula against your own definition. |
| Help with SQL and Python | Give the model the error and the fact it got wrong; expect to need more than one round. |
| Reviewing AI code | Check tools, names, filters, formulas and safety before running; run first in a safe place such as an in-memory database. |
| Completing the analysis | Finish the code yourself where needed, and cross-check the answer with a second method. |
| **Practical value** | A question about a discount now has a checked answer, with a note on how much data it rests on. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
