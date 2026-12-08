# <font color='#1d4ed8'>Lecture Script: Making Decisions: Conditionals and Boolean Logic</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Pay a cashback by amount, one rule at a time | Write conditional logic with if, elif, and else | 30 |
| 2 | Decide who is allowed a cashback at all | Combine conditions with and, or, and not | 30 |
| 3 | Follow the rule line by line for one payment | Trace how a decision block executes step by step | 24 |
| 4 | Build the full cashback rule and test it | Solve a small real-world decision problem in code | 24 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Topics 1 and 2 are the longest. Each has a real bug from the Problem Statement, so give learners time to predict before you run. In Topic 4, ask each learner to run two rows of the test table themselves.
> All outputs below come from a real Python 3 run. For an error, Colab shows a longer traceback. The script shows only its last line.

---

## <font color='blue'>Scenario</font>

It is the first week of December at a PhonePe-style payments app. Let's call it PayKaro. The growth team is running a weekend UPI cashback offer:

| Rule | Value |
|:--|:--|
| Who can get it | New users, or any payment of ₹200 or more |
| Who never gets it | Accounts flagged by the fraud team |
| ₹50 cashback | payment of ₹1,000 or more |
| ₹25 cashback | payment of ₹500 to ₹999 |
| ₹10 cashback | any other payment that is allowed a cashback |

Each payment has five fields: `txn_id`, `customer`, `amount`, `is_new_user` and `is_flagged`. Five payments matter today:

| txn_id | customer | amount | is_new_user | is_flagged |
|:-:|:--|:-:|:-:|:-:|
| 2041 | Aditi | 1200 | False | False |
| 2058 | Farhan | 150 | True | False |
| 2073 | Gauri | 650 | True | True |
| 2090 | Harsh | 180 | False | False |
| 2105 | Ira | 500 | False | False |

> <font color="red">**🎯 Instructor Note**</font> PhonePe is only the setting. Don't say it uses this offer or this data. The 120 payments in `data/upi_cashback_txns.csv` are invented for teaching. Learners type the values by hand, as in the last session.

---

## <font color='blue'>Problem Statement</font>

An analyst wrote the first draft of the cashback rule on Friday. It ran on 120 weekend payments with no error and paid ₹950 in total. The team was pleased, because that was under budget.

On Monday the complaints came in. Aditi paid ₹1,200 and got ₹10, not ₹50. In all, 46 payments got ₹10 instead of ₹25 or ₹50. Worse, 4 flagged accounts, Gauri's among them, were paid a cashback the fraud team had blocked. The draft had two small mistakes: the amount checks were in the wrong order, and one line was missing a pair of brackets.

> <font color='purple'>**How can a rule run with no error and still pay the wrong people the wrong amount, and how do we prove that a rule is right?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Gauri is a new user. She paid ₹650, and her account is flagged. How much should she get?" Options: ₹0, ₹10, ₹25, ₹50. Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Last session gave us values, comparisons and `True` or `False`. Today we act on those answers. Each tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `if`, `elif`, `else`, `:` and indentation | run a block of lines only when a condition is True, and stop at the first rule that fits |
| 2 | `and`, `or`, `not`, brackets | join two or more conditions into one yes-or-no answer |
| 3 | a trace table, `print()` at each check, an `if` inside an `if` | follow which line runs, in order, for one payment |
| 4 | the full rule, a test table with edge values | turn the written offer into code and prove it on known answers |

---

## <font color='blue'>How: Walking Through the Cashback Rule</font>

```mermaid
flowchart LR
    A["Topic 1<br>Tiers with if, elif, else"] --> B["Topic 2<br>Who is allowed: and, or, not"]
    B --> C["Topic 3<br>Trace one payment"]
    C --> D["Topic 4<br>Full rule and tests"]
    D --> E["Closing<br>Draft versus fixed"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Pay a Cashback by Amount, One Rule at a Time</font> `30 min`

> <font color='purple'>**Last session, `amount >= 1000` gave us True or False. How do we make the program do something only when it is True?**</font>

In Advanced Problem Solving with SQL you used `CASE WHEN`. It checks rules from top to bottom and stops at the first true one. Python's `if`, `elif` and `else` work the same way, but they choose which lines run, not only which label to show.

### <font color='green'>Example: one rule with if</font>

> <font color='purple'>**Aditi paid ₹1,200. Does the program print her cashback?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: both lines print. Then ask what prints for ₹150, before showing the next cell.

```python
amount = 1200
if amount >= 1000:
    print("Cashback: ₹50")
print("Payment done")
```

**Output**

```
Cashback: ₹50
Payment done
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `if` is followed by a condition and a colon `:`. The colon says "a block starts on the next line".
- **Line 3** This line is indented by 4 spaces, so it belongs to the `if`. It runs only when the condition is True.
- **Line 4** It is not indented, so it is outside the `if`. It runs every time.

Now the same cell with Farhan's ₹150:

```python
amount = 150
if amount >= 1000:
    print("Cashback: ₹50")
print("Payment done")
```

**Output**

```
Payment done
```

> <font color='green'>**Result**</font> The condition is False, so Python skips the indented line and goes on to the next line that is not indented.

### <font color='green'>Extending it: else for the other case</font>

> <font color='purple'>**Harsh paid ₹180. How do we print a message when the rule is not met?**</font>

```python
amount = 180
if amount >= 200:
    print("Cashback: ₹10")
else:
    print("No cashback")
print("Payment done")
```

**Output**

```
No cashback
Payment done
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2 and 3** The `if` block runs when `amount >= 200` is True.
- **Lines 4 and 5** `else:` has no condition. Its block runs when the `if` condition is False.
- Exactly one of the two blocks runs, never both and never neither.

### <font color='green'>Extending it: elif for more than two cases</font>

> <font color='purple'>**Ira paid exactly ₹500. Which tier does she get?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask for a guess. Ira's ₹500 is at the edge, and `>=` puts her in the ₹25 tier.

```python
amount = 500
if amount >= 1000:
    print("Cashback: ₹50")
elif amount >= 500:
    print("Cashback: ₹25")
elif amount >= 200:
    print("Cashback: ₹10")
else:
    print("No cashback")
```

**Output**

```
Cashback: ₹25
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** 500 >= 1000 is False, so Python moves on.
- **Line 4** `elif` means "else, if". 500 >= 500 is True, so it prints ₹25.
- **Lines 6 to 9** They are never checked. Once one block runs, Python skips the rest of the chain.

### <font color='green'>Extending it: the order of the rules matters</font>

> <font color='purple'>**This is the analyst's draft order, smallest amount first. What does Aditi's ₹1,200 get?**</font>

> <font color="red">**🎯 Instructor Note**</font> Many learners expect ₹50, because the ₹50 rule is still in the code. Let them commit to a guess first.

```python
amount = 1200
if amount >= 200:
    print("Cashback: ₹10")
elif amount >= 500:
    print("Cashback: ₹25")
elif amount >= 1000:
    print("Cashback: ₹50")
else:
    print("No cashback")
```

**Output**

```
Cashback: ₹10
```

#### <font color='#c2410c'>Logic Explanation</font>

- 1200 >= 200 is True at the first check, so Python prints ₹10 and stops.
- The ₹25 and ₹50 rules can never run for any amount, because any amount of ₹500 or more is also ₹200 or more.
- Python gives no error or warning. Put the strictest rule first: `>= 1000`, then `>= 500`, then `>= 200`, as you did with `CASE WHEN`.

### <font color='green'>Extending it: indentation is part of the code</font>

> <font color='purple'>**What if the line under `if` is not indented?**</font>

```python
amount = 1200
if amount >= 1000:
print("Cashback: ₹50")
```

**Output** (last line of the error)

```
IndentationError: expected an indented block after 'if' statement on line 2
```

#### <font color='#c2410c'>Logic Explanation</font>

- Python uses indentation to know which lines belong to the `if`. In Colab, pressing Enter after a colon indents the next line for you.
- Use 4 spaces. Every line in one block needs the same indent.
- The error names the line of the `if` that has no block.

### <font color='purple'>Quiz 1</font>

**Question:** `amount` is 1000. The rule is `if amount > 1000:` print "₹50", `elif amount > 500:` print "₹25", `else:` print "₹10". What is printed?

**Options:**
- A) ₹50
- B) ₹25
- C) ₹10
- D) Nothing

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: 1000 > 1000 is False. `>` does not include the edge value, so ₹1,000 misses the ₹50 tier.
- **B)** Correct: the first check is False, and 1000 > 500 is True, so ₹25 is printed.
- **C)** Wrong: `else` runs only when every check above it is False.
- **D)** Wrong: a chain with `else` always runs exactly one block.

---

## <font color='blue'>Topic 2: Decide Who Is Allowed a Cashback at All</font> `30 min`

> <font color='purple'>**The offer has two facts to check, new user or ₹200, and a third that blocks it, flagged. How do we join them into one answer?**</font>

In Filtering: WHERE and Operators you joined conditions with `AND` and `OR` in a `WHERE` clause. Python uses the same words, written in lowercase: `and`, `or` and `not`.

### <font color='green'>Example: or for "either one is enough"</font>

> <font color='purple'>**Farhan is new and paid ₹150. Harsh is not new and paid ₹180. Is each one allowed?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: True for Farhan, because being new is enough, and False for Harsh, because both facts are False.

```python
is_new_user = True
amount = 150
print(is_new_user or amount >= 200)
is_new_user = False
amount = 180
print(is_new_user or amount >= 200)
```

**Output**

```
True
False
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `or` gives True when at least one side is True. Farhan is new, so the answer is True even though ₹150 is under ₹200.
- **Line 6** For Harsh, both sides are False, so `or` gives False.

### <font color='green'>Extending it: the rules of and, or and not</font>

> <font color='purple'>**What do `and`, `or` and `not` give for every mix of True and False?**</font>

```python
print(True and True, True and False, False and False)
print(True or True, True or False, False or False)
print(not True, not False)
```

**Output**

```
True False False
True True False
False True
```

#### <font color='#c2410c'>Code Explanation</font>

| Word | Gives True when | Everyday meaning |
|:--|:--|:--|
| `and` | both sides are True | "new user **and** not flagged" |
| `or` | at least one side is True | "new user **or** ₹200 and above" |
| `not` | the value is False | "**not** flagged" |

### <font color='green'>Extending it: and with not, for Gauri</font>

> <font color='purple'>**Gauri is new and paid ₹650, but her account is flagged. Is she allowed?**</font>

```python
is_new_user = True
amount = 650
is_flagged = True
print(not is_flagged)
eligible = (is_new_user or amount >= 200) and not is_flagged
print(eligible)
```

**Output**

```
False
False
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `not` flips True to False. Gauri is flagged, so "not flagged" is False.
- **Line 5** The brackets are worked out first: new or ₹200 and above gives True. Then `True and False` gives False.
- The result is stored as a bool, as you did with `free_delivery` last session.

### <font color='green'>Extending it: and runs before or</font>

> <font color='purple'>**The analyst's draft left out the brackets. Does that change Gauri's answer?**</font>

> <font color="red">**🎯 Instructor Note**</font> This is the second bug from the Problem Statement. Ask learners to predict `draft` before running.

```python
is_new_user = True
amount = 650
is_flagged = True
draft = is_new_user or amount >= 200 and not is_flagged
fixed = (is_new_user or amount >= 200) and not is_flagged
print(draft, fixed)
```

**Output**

```
True False
```

#### <font color='#c2410c'>Logic Explanation</font>

- Python works out `and` before `or`, just as `*` runs before `+`. So the draft reads as `is_new_user or (amount >= 200 and not is_flagged)`.
- Gauri is new, so the left side of `or` is True and the whole answer is True. The flag is never applied to new users.
- SQL has the same order for `AND` and `OR`. When you mix the two, always add brackets.

### <font color='green'>Extending it: a range in one line</font>

> <font color='purple'>**How do we ask "between ₹500 and ₹999"?**</font>

```python
amount = 650
print(amount >= 500 and amount < 1000)
print(500 <= amount < 1000)
```

**Output**

```
True
True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Two comparisons joined by `and`.
- **Line 3** Python also lets you chain them, as in maths. Both lines mean the same thing.

### <font color='purple'>Quiz 2</font>

**Question:** What does `print(True or False and False)` show?

**Options:**
- A) True
- B) False
- C) An error
- D) None

**Correct Answer:** A

**Explanation:**
- **A)** Correct: `and` runs first, and `False and False` gives False. Then `True or False` gives True.
- **B)** Wrong: this works from left to right, `(True or False) and False`. Python does `and` first.
- **C)** Wrong: `and` and `or` can be mixed freely. Only the order needs care.
- **D)** Wrong: `and` and `or` always give a value, and here it is a bool.

---

## <font color='blue'>Topic 3: Follow the Rule Line by Line for One Payment</font> `24 min`

> <font color='purple'>**The code looks right, but how do we see what Python actually does for one payment?**</font>

To **trace** a decision block means to go through it one line at a time and write down each check and its answer. It is how you find bugs such as the two in the draft.

### <font color='green'>Example: a trace table for a ₹650 payment</font>

> <font color='purple'>**A returning customer who is not flagged pays ₹650. Which checks run, and what does she get?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to fill the trace table below in chat, one row at a time, before running the cell.

| Order | Check | Answer | What happens next |
|:-:|:--|:-:|:--|
| 1 | `(is_new_user or amount >= 200) and not is_flagged` | True | go on to the tiers |
| 2 | `amount >= 1000` | False | try the next rule |
| 3 | `amount >= 500` | True | pay ₹25 and stop |
| 4 | `else` | not reached | skipped |

Now print each check to confirm the table:

```python
amount = 650
is_new_user = False
is_flagged = False
print("check 1: eligible?", (is_new_user or amount >= 200) and not is_flagged)
print("check 2: 1000 or more?", amount >= 1000)
print("check 3: 500 or more?", amount >= 500)
```

**Output**

```
check 1: eligible? True
check 2: 1000 or more? False
check 3: 500 or more? True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 4 to 6** Each `print()` shows a label and the value of one check. This is the printing habit from last session, now used on conditions.
- The printed answers match rows 1 to 3 of the trace table, so the ₹25 tier is right.

> <font color='green'>**Result**</font> Trace the checks first, then trust the result. The first True check in the chain decides the tier.

### <font color='green'>Extending it: an if inside an if</font>

> <font color='purple'>**Farhan is new, paid ₹150, and is not flagged. Which line runs?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to point at the line that runs before you run the cell. Expected: line 7.

```python
amount = 150
is_new_user = True
is_flagged = False
if (is_new_user or amount >= 200) and not is_flagged:
    if amount >= 500:
        print("Cashback: ₹25 or more")
    else:
        print("Cashback: ₹10")
else:
    print("No cashback")
```

**Output**

```
Cashback: ₹10
```

#### <font color='#c2410c'>Logic Explanation</font>

- **Line 4** The outer check is True, so Python enters the block indented under it.
- **Line 5** The inner check, 150 >= 500, is False, so it goes to the inner `else` on line 7.
- **Line 9** The outer `else` is skipped. Each `else` pairs with the `if` at the same indent.
- An `if` inside an `if` is called **nested**. Use it when the second question only makes sense after the first is True.

### <font color='purple'>Quiz 3</font>

**Question:** `amount` is 650. What does this code print?

```python
if amount >= 200:
    print("A")
if amount >= 500:
    print("B")
elif amount >= 1000:
    print("C")
else:
    print("D")
```

**Options:**
- A) A only
- B) B only
- C) A and B
- D) A, B and C

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: the second `if` starts a new chain, so it is checked even after "A" is printed.
- **B)** Wrong: the first `if` is its own chain, and 650 >= 200 is True, so "A" is printed.
- **C)** Correct: two separate chains. The first prints "A". In the second, 650 >= 500 is True, so it prints "B" and skips the rest.
- **D)** Wrong: "C" is in the same chain as "B", and only one block per chain runs. Also, 650 is not 1000 or more.

---

## <font color='blue'>Topic 4: Build the Full Cashback Rule and Test It</font> `24 min`

> <font color='purple'>**We have the tiers, the "allowed" check and the trace habit. How do we put the whole offer into code and prove it is right?**</font>

### <font color='green'>Example: the full rule for Gauri</font>

> <font color='purple'>**What does the fixed rule pay Gauri?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: not eligible, so ₹0. Remind learners that Colab keeps the values from the first cell for the second cell.

Cell 1 holds the inputs and the "allowed" check:

```python
amount = 650
is_new_user = True
is_flagged = True
eligible = (is_new_user or amount >= 200) and not is_flagged
print("eligible:", eligible)
```

**Output**

```
eligible: False
```

Cell 2 holds the tiers:

```python
if not eligible:
    cashback = 0
elif amount >= 1000:
    cashback = 50
elif amount >= 500:
    cashback = 25
else:
    cashback = 10
print("cashback:", cashback)
```

**Output**

```
cashback: 0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Cell 1, line 4** The brackets from Topic 2 make sure the flag applies to every customer.
- **Cell 2, line 1** The "not allowed" case comes first, so a flagged account never reaches a tier.
- **Cell 2, lines 3 to 8** The tiers run from the largest amount to the smallest, as in Topic 1. Each block stores a number in `cashback` instead of printing it, so the value can be used later.
- **Cell 2, line 9** One `print()` at the end, after the chain.

### <font color='green'>Extending it: change only the inputs</font>

> <font color='purple'>**Aditi paid ₹1,200. She is not new and not flagged. Does she now get ₹50?**</font>

Change the three inputs in Cell 1 and run both cells again:

```python
amount = 1200
is_new_user = False
is_flagged = False
eligible = (is_new_user or amount >= 200) and not is_flagged
print("eligible:", eligible)
```

**Output**

```
eligible: True
```

Cell 2 is unchanged. Running it again gives:

**Output**

```
cashback: 50
```

> <font color='green'>**Result**</font> The rule is written once, and only the inputs change.

### <font color='green'>Extending it: a test table with the edge values</font>

> <font color='purple'>**How do we know the rule is right for every case, not just two?**</font>

> <font color="red">**🎯 Instructor Note**</font> Give each learner two rows. They change the inputs in Cell 1, run both cells and post the cashback in chat. Every row's answer is known before the run.

| txn_id | amount | is_new_user | is_flagged | Why this row | Expected | Result |
|:-:|:-:|:-:|:-:|:--|:-:|:-:|
| 2033 | 200 | False | False | exactly at the ₹200 edge | ₹10 | ₹10 |
| 2090 | 180 | False | False | under ₹200 and not new | ₹0 | ₹0 |
| 2058 | 150 | True | False | under ₹200 but new | ₹10 | ₹10 |
| 2105 | 500 | False | False | exactly at the ₹500 edge | ₹25 | ₹25 |
| 2067 | 1000 | False | False | exactly at the ₹1,000 edge | ₹50 | ₹50 |
| 2041 | 1200 | False | False | the draft's first bug | ₹50 | ₹50 |
| 2073 | 650 | True | True | the draft's second bug | ₹0 | ₹0 |

#### <font color='#c2410c'>Logic Explanation</font>

- A **test case** is an input whose correct answer you know before you run the code.
- Test each edge (₹200, ₹500, ₹1,000), one value just below an edge (₹180), and each special case (new user, flagged).
- Either bug in the draft would fail one of these rows: 2041 would show ₹10, and 2073 would show ₹10.

<p align="center"><img src="images/cb_01_fixed_tiers.png" alt="Bar chart of cashback for 120 payments under the fixed rule: 29 payments get 0 rupees, 45 get 10 rupees, 29 get 25 rupees and 17 get 50 rupees" width="900"></p>

> <font color='green'>**Result**</font> On all 120 payments, the fixed rule gives ₹50 to 17 payments, ₹25 to 29, ₹10 to 45 and ₹0 to 29.

### <font color='purple'>Quiz 4</font>

**Question:** A new user pays ₹1,500, and her account is flagged. What cashback does the fixed rule give?

**Options:**
- A) ₹50
- B) ₹10
- C) ₹25
- D) ₹0

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: ₹1,500 is in the ₹50 tier, but `not eligible` is checked first and is True.
- **B)** Wrong: this is what the draft paid, because its tiers checked ₹200 first.
- **C)** Wrong: ₹1,500 is not in the ₹500 to ₹999 tier, and the account is flagged anyway.
- **D)** Correct: `(True or True) and not True` gives False, so the first block sets `cashback = 0`.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**Do the two fixes change Gauri's and Aditi's results?**</font>

```python
is_new_user = True
amount = 650
is_flagged = True
print("draft:", is_new_user or amount >= 200 and not is_flagged)
print("fixed:", (is_new_user or amount >= 200) and not is_flagged)
```

**Output**

```
draft: True
fixed: False
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** Without brackets, `and` runs first, so the flag never applies to a new user like Gauri.
- **Line 5** With brackets, Gauri is blocked. Together with the largest-first tiers from Topic 1, Aditi now gets ₹50 instead of ₹10.

### <font color='green'>Outcome</font>

The mentor ran both rules on all 120 payments in `data/upi_cashback_txns.csv`:

| | Draft rule | Fixed rule |
|:--|:-:|:-:|
| Order of the amount checks | ₹200 first | ₹1,000 first |
| "Allowed" check | no brackets | `(new or ₹200 and above) and not flagged` |
| Payments paid ₹50 / ₹25 / ₹10 / ₹0 | 0 / 0 / 95 / 25 | 17 / 29 / 45 / 29 |
| Payments paid less than the offer promised | 46 | 0 |
| Flagged accounts paid | 4 | 0 |
| Total cashback | ₹950 | ₹2,025 |

<p align="center"><img src="images/cb_02_outcome.png" alt="Two charts comparing the draft rule with the fixed rule over 120 payments: the draft puts 95 payments in the 10 rupee tier and none in the 25 or 50 rupee tiers, while the fixed rule gives 45, 29 and 17; total cashback is 950 rupees for the draft and 2,025 rupees for the fixed rule" width="900"></p>

> <font color='green'>**Therefore,**</font> the draft's low total came from two mistakes, not from savings. Checking the ₹200 rule first meant no one could reach ₹25 or ₹50. Leaving out the brackets let `and` run before `or`, so 4 flagged new users were paid. The fixed rule checks "not allowed" first, then the tiers from largest to smallest, with brackets around the `or`. It pays ₹2,025 to the right 91 payments and passes all 7 test cases.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: Gauri should get ₹0, because her account is flagged. The draft paid her ₹10.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Conditional logic with if, elif and else | A colon starts a block, and indented lines belong to it. Python runs the first True block in a chain and skips the rest, so put the strictest rule first. |
| Combining conditions with and, or and not | `and` needs both sides True, `or` needs one, and `not` flips. `and` runs before `or`, so add brackets whenever you mix them. |
| Tracing a decision block | Write each check, its answer and what happens next. Print the checks with labels to confirm the trace. Each new `if` starts a new chain. |
| Solving a real decision problem | Put the "not allowed" case first, then the tiers. Write the rule once, change only the inputs, and test each edge with a known answer. |
| **Practical value** | Business rules such as offers, fees, discounts and fraud blocks are all `if` chains. A short trace and a 7-row test table would have caught both bugs before ₹950 was paid to the wrong mix of people. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
