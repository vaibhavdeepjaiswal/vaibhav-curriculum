# <font color='#1d4ed8'>Lecture Script: Repeating Work: Loops and Control Flow</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Repeat one job for every berth, name and fare | Write for loops over ranges and sequences | 30 |
| 2 | Keep booking while the wallet can pay | Write while loops for condition-based repetition | 26 |
| 3 | Skip failed payments and stop when seats run out | Control loop flow with break and continue | 30 |
| 4 | Count and price passengers inside a loop | Combine loops with conditionals to process items | 22 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Topics 1 and 3 are the longest. Topic 3 holds both bugs from the Problem Statement. Ask learners to predict the printed lines before every run, and to type each loop in their own notebook.
> All outputs below come from a real Python 3 run.

---

## <font color='blue'>Scenario</font>

It is 8 a.m. at an IRCTC-style train booking app. Let's call it RailSeat. Every morning, cancellations free up a few seats on each train, and the app confirms people from the waitlist in order.

| Rule | Value |
|:--|:--|
| Order | Waitlist position 1 first, then 2, and so on |
| Who is skipped | A passenger whose payment failed |
| When to stop | The moment the freed seats are used up |

Today's first train is 12951. It has **6 freed seats** and **10 people on the waitlist**:

| Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Passenger | Asha | Dev | Farah | Gopal | Ishita | Jatin | Kavya | Omar | Pranav | Ritu |
| Payment | paid | failed | paid | paid | paid | paid | paid | failed | paid | paid |

> <font color="red">**🎯 Instructor Note**</font> IRCTC is only the setting. Don't say it uses these rules or this data. The 120 waitlist rows for 12 trains in `data/tatkal_waitlist.csv` are invented for teaching. Learners type the short lists by hand today.

---

## <font color='blue'>Problem Statement</font>

The app's first version had a loop that went through the waitlist and confirmed each passenger. It ran without an error. On train 12951 it confirmed all 10 people for 6 seats, including Dev and Omar, whose payments had failed. The seat counter ended at −4.

Across all 12 trains that morning, it confirmed 120 passengers for 67 freed seats. That meant 53 people turned up at the station with a ticket for a seat that did not exist, and 11 of them had never paid.

> <font color='purple'>**How do we make a loop skip the people it should skip, and stop at exactly the right moment?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Train 12951 has 6 freed seats. Dev and Omar's payments failed. Who is the last passenger to be confirmed?" Options: Jatin, Kavya, Pranav, Ritu. Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Last session, `if` decided whether a block runs once. Today a block runs again and again. Each tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `for ... in range(...)`, `for ... in` a list or a string | run the same lines once for every number or every item |
| 2 | `while condition:` | run the same lines again and again while a condition stays True |
| 3 | `continue`, `break` | skip the rest of this round, or leave the loop at once |
| 4 | `if` inside a loop, a counter, a running total | look at each item and act on it by a rule |

---

## <font color='blue'>How: Walking Through the Waitlist</font>

```mermaid
flowchart LR
    A["Topic 1<br>for over berths and names"] --> B["Topic 2<br>while the wallet can pay"]
    B --> C["Topic 3<br>continue and break"]
    C --> D["Topic 4<br>if inside a loop"]
    D --> E["Closing<br>Draft versus fixed"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Repeat One Job for Every Berth, Name and Fare</font> `30 min`

> <font color='purple'>**We need to print a line for each of 6 freed berths. Do we write `print` 6 times?**</font>

In the session on variables you stored one value at a time. A **loop** runs the same lines once for each value in a series. A `for` loop takes the values one by one and gives each a name while its round runs.

### <font color='green'>Example: one line per berth with range</font>

> <font color='purple'>**How do we print berths 1 to 6?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask what the last number printed will be. Common guess: 7. Answer: 6, because `range` stops before its second number.

```python
for berth in range(1, 7):
    print("Berth", berth, "is free")
```

**Output**

```
Berth 1 is free
Berth 2 is free
Berth 3 is free
Berth 4 is free
Berth 5 is free
Berth 6 is free
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `range(1, 7)` gives the numbers 1, 2, 3, 4, 5 and 6. It starts at the first number and stops just before the second. Each round, `berth` holds the next number.
- **Line 2** The indented line is the **loop body**. It runs once per number, so 6 times.
- The colon and the 4-space indent work exactly as they did for `if`.

### <font color='green'>Extending it: a loop over a list of names</font>

> <font color='purple'>**How do we go through the 10 names on the waitlist?**</font>

A **list** is a series of values in square brackets, separated by commas. Today we only loop over them.

```python
waitlist = ["Asha", "Dev", "Farah", "Gopal", "Ishita",
            "Jatin", "Kavya", "Omar", "Pranav", "Ritu"]
for name in waitlist:
    print("Checking", name)
```

**Output**

```
Checking Asha
Checking Dev
Checking Farah
Checking Gopal
Checking Ishita
Checking Jatin
Checking Kavya
Checking Omar
Checking Pranav
Checking Ritu
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 and 2** One list, written across two lines because it is long.
- **Line 3** `for name in waitlist` gives each name in order, from position 1 to position 10. No numbers are needed.
- The loop ends by itself when the list runs out.

### <font color='green'>Extending it: a running total</font>

> <font color='purple'>**The 6 confirmed tickets cost these fares. What is the total?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask why `total = 0` must come before the loop. Answer: inside the loop it would reset to 0 every round.

```python
fares = [1450, 2085, 1450, 2085, 1450, 1450]
total = 0
for fare in fares:
    total = total + fare
print("Total fare:", total)
```

**Output**

```
Total fare: 9970
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** The total starts at 0, before the loop.
- **Line 4** Each round adds one fare to the total. After 6 rounds it holds the sum.
- **Line 5** Not indented, so it runs once, after the loop ends. In SQL this was `SUM(fare)`.

### <font color='green'>Extending it: range with a step, and a loop over text</font>

> <font color='purple'>**What else can a for loop walk through?**</font>

```python
for coach_seat in range(1, 25, 8):
    print("Window seat", coach_seat)
```

**Output**

```
Window seat 1
Window seat 9
Window seat 17
```

```python
pnr = "4521"
for digit in pnr:
    print(digit)
```

**Output**

```
4
5
2
1
```

#### <font color='#c2410c'>Code Explanation</font>

- **First cell** A third number in `range` is the **step**: start at 1, add 8 each time, and stop before 25.
- **Second cell** A string is also a series, of characters. The loop gives one character per round.

### <font color='purple'>Quiz 1</font>

**Question:** What does `for n in range(2, 10, 3): print(n)` print?

**Options:**
- A) 2, 3, 4, 5, 6, 7, 8, 9
- B) 2, 5, 8
- C) 2, 5, 8, 11
- D) 3, 6, 9

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: this ignores the step of 3.
- **B)** Correct: start at 2, add 3 each time, and stop before 10.
- **C)** Wrong: 11 is past the stop value of 10.
- **D)** Wrong: the range starts at 2, not 3.

---

## <font color='blue'>Topic 2: Keep Booking While the Wallet Can Pay</font> `26 min`

> <font color='purple'>**A `for` loop needs to know its items in advance. What if we only know a rule, such as "keep going while there is money"?**</font>

A `while` loop checks a condition before every round. It runs the body while the condition is True, and stops the first time it is False.

### <font color='green'>Example: book tickets while the wallet covers the fare</font>

> <font color='purple'>**A travel agent's wallet holds ₹3,000. Each ticket costs ₹745. How many tickets can they book?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask for a guess first. Expected: 4 tickets, with ₹20 left. 3000 ÷ 745 is about 4.03.

```python
balance = 3000
fare = 745
tickets = 0
while balance >= fare:
    balance = balance - fare
    tickets = tickets + 1
print("Tickets booked:", tickets)
print("Balance left:", balance)
```

**Output**

```
Tickets booked: 4
Balance left: 20
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** Before each round, Python checks `balance >= fare`. It is True at 3000, 2255, 1510 and 765.
- **Lines 5 and 6** Each round pays one fare and counts one ticket. This line changes the balance, and that change is what lets the loop end.
- After 4 rounds the balance is 20, `20 >= 745` is False, and the loop stops.

### <font color='green'>Extending it: watch each round</font>

> <font color='purple'>**What is the balance at the start of each round with ₹1,600?**</font>

```python
balance = 1600
fare = 745
while balance >= fare:
    print("Before booking:", balance)
    balance = balance - fare
print("Stopped at:", balance)
```

**Output**

```
Before booking: 1600
Before booking: 855
Stopped at: 110
```

#### <font color='#c2410c'>Logic Explanation</font>

- The condition is checked at the top of each round. 1600 and 855 pass, and 110 fails.
- A `print()` inside the loop is the fastest way to trace it, as you traced `if` chains last session.

### <font color='green'>Extending it: when the loop never runs, and when it never stops</font>

> <font color='purple'>**What if the wallet holds only ₹500?**</font>

```python
balance = 500
fare = 745
while balance >= fare:
    balance = balance - fare
print("Balance left:", balance)
```

**Output**

```
Balance left: 500
```

#### <font color='#c2410c'>Logic Explanation</font>

- The condition is False before the first round, so the body runs 0 times. This is not an error.
- If line 4 were missing, the balance would never change. The condition would stay True forever, and the cell would never finish. This is an **infinite loop**. In Colab, press the stop button on the cell to end it.
- Use `for` when you know the items or the count. Use `while` when you only know the rule for stopping.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
seats = 5
while seats > 0:
    seats = seats - 2
print(seats)
```

**Options:**
- A) 0
- B) 1
- C) -1
- D) Nothing, because it never stops

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: seats go 5, 3, 1, −1 and never land on 0.
- **B)** Wrong: at 1, `1 > 0` is True, so one more round runs.
- **C)** Correct: at −1 the condition is False, the loop stops, and −1 is printed.
- **D)** Wrong: the value changes every round, so the condition becomes False.

---

## <font color='blue'>Topic 3: Skip Failed Payments and Stop When Seats Run Out</font> `30 min`

> <font color='purple'>**A plain loop treats every item the same. How do we skip one passenger, or end the loop early?**</font>

### <font color='green'>Example: the first version, as it ran</font>

> <font color='purple'>**What did the first version do on train 12951?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask what the seat counter will show at the end. Expected: −4, because 10 people were confirmed for 6 seats.

```python
waitlist = ["Asha", "Dev", "Farah", "Gopal", "Ishita",
            "Jatin", "Kavya", "Omar", "Pranav", "Ritu"]
seats = 6
for name in waitlist:
    print("Confirmed:", name)
    seats = seats - 1
print("Seats left:", seats)
```

**Output**

```
Confirmed: Asha
Confirmed: Dev
Confirmed: Farah
Confirmed: Gopal
Confirmed: Ishita
Confirmed: Jatin
Confirmed: Kavya
Confirmed: Omar
Confirmed: Pranav
Confirmed: Ritu
Seats left: -4
```

#### <font color='#c2410c'>Logic Explanation</font>

- The loop has no rule for failed payments and no rule for "seats are gone". It does the same thing 10 times.
- Python sees nothing wrong. A negative seat count is still a valid number.

### <font color='green'>Extending it: continue skips one round</font>

> <font color='purple'>**How do we skip Dev and Omar?**</font>

> <font color="red">**🎯 Instructor Note**</font> `name in failed` asks "is this name in the list?". It gives True or False, so it fits an `if`.

```python
failed = ["Dev", "Omar"]
for name in waitlist:
    if name in failed:
        continue
    print("Paid:", name)
```

**Output**

```
Paid: Asha
Paid: Farah
Paid: Gopal
Paid: Ishita
Paid: Jatin
Paid: Kavya
Paid: Pranav
Paid: Ritu
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** For Dev and Omar the condition is True.
- **Line 4** `continue` skips the rest of this round and moves straight on to the next name. The loop keeps going.
- 8 people paid, but there are only 6 seats. We still need a way to stop.

### <font color='green'>Extending it: break ends the loop</font>

> <font color='purple'>**How do we stop once the 6 seats are used?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to trace Omar, then Pranav. Omar meets `continue` first. Pranav reaches `seats == 0`, which is True, so the loop breaks.

```python
seats = 6
for name in waitlist:
    if name in failed:
        continue
    if seats == 0:
        break
    print("Confirmed:", name)
    seats = seats - 1
print("Seats left:", seats)
```

**Output**

```
Confirmed: Asha
Confirmed: Farah
Confirmed: Gopal
Confirmed: Ishita
Confirmed: Jatin
Confirmed: Kavya
Seats left: 0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3 and 4** Skip a failed payment and move to the next name.
- **Lines 5 and 6** `break` leaves the whole loop at once. No more names are checked, and Python goes to line 9.
- **Lines 7 and 8** They run only for a paid passenger while seats remain.
- Pranav and Ritu stay on the waitlist for the next cancellation.

| Word | What it does | Loop keeps going? |
|:--|:--|:-:|
| `continue` | skips the rest of this round | yes |
| `break` | ends the whole loop | no |

<p align="center"><img src="images/lc_01_seats_left.png" alt="Line chart of seats left after each of 10 passengers on train 12951: the draft loop falls from 5 to minus 4, while the fixed loop stays flat at Dev's failed payment, reaches 0 at Kavya, skips Omar and stops" width="900"></p>

> <font color='green'>**Result**</font> Exactly 6 passengers are confirmed, all of them paid, and the counter never goes below 0.

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
for n in range(1, 7):
    if n == 3:
        continue
    if n == 5:
        break
    print(n)
```

**Options:**
- A) 1, 2, 3, 4
- B) 1, 2, 4, 6
- C) 1, 2
- D) 1, 2, 4

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: at 3, `continue` skips the `print`.
- **B)** Wrong: at 5, `break` ends the loop, so 6 is never reached.
- **C)** Wrong: `continue` skips only that round. The loop goes on to 4.
- **D)** Correct: 1 and 2 print, 3 is skipped, 4 prints, and 5 ends the loop.

---

## <font color='blue'>Topic 4: Count and Price Passengers Inside a Loop</font> `22 min`

> <font color='purple'>**The loop gives us one passenger at a time. How do we treat each one by a rule?**</font>

Put an `if`, `elif`, `else` chain inside the loop body. The chain runs once per item, so each item gets its own decision.

### <font color='green'>Example: count seniors and children</font>

> <font color='purple'>**The coach team wants to know how many seniors (60 or older) and children (under 12) are on board.**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: 2 seniors (67 and 61) and 1 child (8).

```python
ages = [34, 67, 8, 61, 45, 29]
seniors = 0
children = 0
for age in ages:
    if age >= 60:
        seniors = seniors + 1
    elif age < 12:
        children = children + 1
print("Seniors:", seniors, "Children:", children)
```

**Output**

```
Seniors: 2 Children: 1
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2 and 3** Two counters, both starting at 0 before the loop.
- **Lines 5 to 8** For each age, the chain adds 1 to the right counter. Adults match no rule, so nothing happens for them.
- **Line 9** One print, after the loop.

### <font color='green'>Extending it: price each ticket by its class</font>

> <font color='purple'>**Six tickets in different classes. What is the total fare?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to work out the total by hand first: 2085 + 3 × 1450 + 2 × 545 = 7525.

```python
classes = ["3A", "SL", "3A", "2A", "SL", "3A"]
total = 0
for c in classes:
    if c == "2A":
        total = total + 2085
    elif c == "3A":
        total = total + 1450
    else:
        total = total + 545
print("Total fare:", total)
```

**Output**

```
Total fare: 7525
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** One round per ticket.
- **Lines 4 to 9** The chain picks the fare for this ticket's class and adds it to the running total.
- This is the pattern for most data work: loop over the items, decide with `if`, and keep a count or a total.

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
ages = [62, 59, 60, 71]
count = 0
for age in ages:
    if age >= 60:
        count = count + 1
print(count)
```

**Options:**
- A) 3
- B) 2
- C) 4
- D) 1

**Correct Answer:** A

**Explanation:**
- **A)** Correct: 62, 60 and 71 are 60 or more.
- **B)** Wrong: this misses 60, which `>=` includes.
- **C)** Wrong: 59 is under 60.
- **D)** Wrong: `print(count)` is outside the loop, so it shows the final count, not one round.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**Does the fixed loop give the right answer on every train?**</font>

On train 12951, the fixed loop confirmed Asha, Farah, Gopal, Ishita, Jatin and Kavya. It skipped Dev and Omar, and stopped before Pranav. The mentor then ran both loops on all 12 trains in `data/tatkal_waitlist.csv`:

### <font color='green'>Outcome</font>

| | First version | Fixed loop |
|:--|:-:|:-:|
| Loop body | confirm every name | `continue` for failed payments, `break` at 0 seats |
| Passengers confirmed | 120 | 67 |
| Seats freed | 67 | 67 |
| Confirmed without a seat | 53 | 0 |
| Confirmed with a failed payment | 11 | 0 |
| Paid passengers kept on the waitlist | 0 | 42 |

<p align="center"><img src="images/lc_02_outcome.png" alt="Bar chart for 12 trains: the first version confirms 10 passengers on every train, while the fixed loop confirms exactly the number of freed seats, from 4 to 8 per train, 67 in total" width="900"></p>

> <font color='green'>**Therefore,**</font> the first version confirmed every name because its loop had no rule to skip and no rule to stop. Adding `continue` for failed payments and `break` when seats reach 0 confirms exactly 67 paid passengers for 67 freed seats. The other 42 paid passengers stay on the waitlist in order.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: Kavya is the last passenger confirmed. Dev is skipped, so the 6 seats go to Asha, Farah, Gopal, Ishita, Jatin and Kavya.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| for loops over ranges and sequences | `for x in range(start, stop, step)` stops before `stop`. `for x in a_list` or `for ch in a_string` gives each item in order. |
| while loops for condition-based repetition | `while` checks its condition before every round. Something in the body must change it, or the loop never ends. |
| break and continue | `continue` skips the rest of one round, and `break` ends the whole loop. Check the skip rule before the stop rule. |
| Loops with conditionals | Put an `if` chain in the body to treat each item by a rule, and keep counters and totals outside the loop. |
| **Practical value** | Any "go through every row and act on it" job uses this pattern: confirming a waitlist, flagging orders, totalling a bill. Two lines, `continue` and `break`, stopped 53 people from getting a ticket for a seat that did not exist. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
