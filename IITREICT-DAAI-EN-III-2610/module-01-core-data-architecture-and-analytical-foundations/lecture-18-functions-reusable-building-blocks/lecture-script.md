# <font color='#1d4ed8'>Lecture Script: Functions: Reusable Building Blocks</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Write the fare rule once and call it for any ride | Define a function with parameters and call it | 30 |
| 2 | Hand the fare back so other code can use it | Return values from a function and use them | 28 |
| 3 | See why three copies of a rule drift apart | Explain why functions make code reusable and readable | 22 |
| 4 | Split the fare into small functions that work together | Break a small task into functions | 28 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> The difference between `print` and `return` in Topic 2 is where most learners get stuck. Spend the extra time there. Every function in this script is short, so let learners type each one.
> All outputs below come from a real Python 3 run. For an error, the script shows only the last line of the traceback.

---

## <font color='blue'>Scenario</font>

It is December at a Rapido-style bike-taxi app. Let's call it ZipRide. Every ride's fare follows one rule:

| Part | Value |
|:--|:--|
| Base fare | ₹25 |
| Per km | ₹9 (it was ₹8 until 1 December) |
| Per minute | ₹1 |
| Surge | the fare is multiplied by 1.0, 1.2 or 1.5 at busy times |
| Minimum fare | ₹40 |
| Driver payout | 80% of the fare |

The same fare is used in three places: the amount charged to the rider, the receipt the rider gets by email, and the driver's payout. Today's example is ride **R001**: 6.4 km, 18 minutes, surge 1.2.

> <font color="red">**🎯 Instructor Note**</font> Rapido is only the setting. Don't say it uses this fare rule or this data. The 120 rides in `data/bike_taxi_rides.csv` are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

The fare formula had been typed out three times: once in the code that charges the rider, once in the receipt code, and once in the payout code. On 1 December the per-km rate went up from ₹8 to ₹9. A developer updated the charging code and forgot the other two.

In the first week, 118 of 120 riders got a receipt for less than they had paid, ₹1,070.69 less in total. Drivers were paid on the old rate and lost ₹856.54. Every copy of the formula ran without an error. They just no longer agreed.

> <font color='purple'>**How do we write a rule once, use it everywhere, and change it in one place?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Ride R001 (6.4 km, 18 minutes, surge 1.2) was charged ₹120.72. What did its old receipt show?" Options: ₹120.72, ₹113.04, ₹100.60, ₹94.20. Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You have already used functions that Python provides: `print()`, `round()`, `type()` and `range()`. Today you write your own. Each tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `def name(parameters):`, calling with arguments, default values | name a set of steps and run it with different inputs |
| 2 | `return`, `None` | hand a result back to the code that called the function |
| 3 | one function used in three places | change a rule in one spot, and every use follows |
| 4 | functions that call functions, a docstring, `max()` | build a big rule from small, named pieces |

---

## <font color='blue'>How: Walking Through the Fare Rule</font>

```mermaid
flowchart LR
    A["Topic 1<br>def and call"] --> B["Topic 2<br>return a fare"]
    B --> C["Topic 3<br>One rule, three uses"]
    C --> D["Topic 4<br>Small functions together"]
    D --> E["Closing<br>Copies versus one function"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Write the Fare Rule Once and Call It for Any Ride</font> `30 min`

> <font color='purple'>**Last session a loop repeated steps for every item in a list. How do we repeat steps whenever we need them, from anywhere in the code?**</font>

A **function** is a named block of steps. You **define** it once with `def`, and **call** it by its name whenever you need it. A **parameter** is a named input in the definition. An **argument** is the actual value you pass in when you call it.

### <font color='green'>Example: a fare for one distance</font>

> <font color='purple'>**What is the fare for a 6 km ride, and for a 12.5 km ride, before time and surge?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask what happens on lines 1 to 3 alone. Answer: nothing is printed. `def` only stores the steps. They run when the function is called.

```python
def ride_fare(distance_km):
    fare = 25 + 9 * distance_km
    print("Fare:", fare)
ride_fare(6)
ride_fare(12.5)
```

**Output**

```
Fare: 79
Fare: 137.5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `def` starts the definition, `ride_fare` is the name, and `distance_km` is the parameter. The colon and the indented block work as in `if` and `for`.
- **Lines 2 and 3** The **body**: the steps that run on every call.
- **Lines 4 and 5** Two calls. On the first, `distance_km` is 6. On the second, it is 12.5.

### <font color='green'>Extending it: two parameters, and naming the arguments</font>

> <font color='purple'>**The fare also adds ₹1 per minute. How do we pass two inputs?**</font>

```python
def ride_fare(distance_km, minutes):
    fare = 25 + 9 * distance_km + minutes
    print("Fare:", fare)
ride_fare(6, 18)
ride_fare(minutes=30, distance_km=12.5)
```

**Output**

```
Fare: 97
Fare: 167.5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** Arguments are matched to parameters by position: 6 goes to `distance_km` and 18 goes to `minutes`.
- **Line 5** Named arguments can come in any order. They also make a call easier to read.

What if a call leaves one out?

```python
ride_fare(6)
```

**Output** (last line of the error)

```
TypeError: ride_fare() missing 1 required positional argument: 'minutes'
```

> <font color='green'>**Result**</font> The error names the missing parameter. Every parameter needs a value, unless it has a default.

### <font color='green'>Extending it: a default value for surge</font>

> <font color='purple'>**Most rides have no surge. Can we leave it out of most calls?**</font>

```python
def ride_fare(distance_km, minutes, surge=1.0):
    fare = (25 + 9 * distance_km + minutes) * surge
    print("Fare:", round(fare, 2))
ride_fare(6.4, 18)
ride_fare(6.4, 18, 1.2)
```

**Output**

```
Fare: 100.6
Fare: 120.72
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `surge=1.0` is a **default value**. A call that leaves out surge gets 1.0.
- **Line 5** Ride R001 passes 1.2, which replaces the default.
- Parameters with defaults go after the ones without.

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
def ticket(price, count=2):
    print(price * count)
ticket(5)
```

**Options:**
- A) 7
- B) 5
- C) An error, because `count` is missing
- D) 10

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: the body multiplies, it does not add.
- **B)** Wrong: `count` is not 1. It takes its default value of 2.
- **C)** Wrong: `count` has a default, so it can be left out.
- **D)** Correct: `price` is 5 and `count` is 2 by default, so 5 × 2 = 10.

---

## <font color='blue'>Topic 2: Hand the Fare Back So Other Code Can Use It</font> `28 min`

> <font color='purple'>**Our function prints the fare. But the receipt, the payout and the day's total all need the number itself. How do we get it out of the function?**</font>

`return` ends the function and hands a value back to the line that called it. That line can then store it, add to it, or pass it on.

### <font color='green'>Example: print versus return</font>

> <font color='purple'>**Two functions look alike. What do `x` and `y` hold?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Most learners expect `x is 79`. Let them commit to a guess before running.

```python
def fare_printed(distance_km):
    print(25 + 9 * distance_km)
def fare_returned(distance_km):
    return 25 + 9 * distance_km
x = fare_printed(6)
y = fare_returned(6)
print("x is", x, "| y is", y)
```

**Output**

```
79
x is None | y is 79
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** `fare_printed` shows 79 on the screen, but it hands nothing back. A function with no `return` gives `None`, Python's value for "nothing".
- **Line 6** `fare_returned` shows nothing, but it hands back 79, which is stored in `y`.
- `print` is for people to read. `return` is for code to use.

### <font color='green'>Extending it: use the returned values</font>

> <font color='purple'>**What do three rides of 6, 3.5 and 10 km cost in total?**</font>

```python
total = fare_returned(6) + fare_returned(3.5) + fare_returned(10)
print("Total for 3 rides:", total)
```

**Output**

```
Total for 3 rides: 250.5
```

#### <font color='#c2410c'>Code Explanation</font>

- Each call is replaced by the value it returns: 79 + 56.5 + 115.
- A call that returns a value can sit anywhere a value can: in a sum, in an `if`, or inside another call.

### <font color='green'>Extending it: return early for the minimum fare</font>

> <font color='purple'>**A 0.8 km ride works out to ₹36.20. The minimum is ₹40. How does the function handle that?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask which `return` runs for the short ride. Answer: line 4, and line 5 is never reached.

```python
def ride_fare(distance_km, minutes, surge=1.0):
    fare = (25 + 9 * distance_km + minutes) * surge
    if fare < 40:
        return 40
    return round(fare, 2)
print(ride_fare(0.8, 4))
print(ride_fare(6.4, 18, 1.2))
```

**Output**

```
40
120.72
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3 and 4** 25 + 7.2 + 4 = 36.2, which is under 40. `return 40` ends the function at once.
- **Line 5** For R001 the `if` is False, so this line returns the rounded fare.
- A function stops at the first `return` it reaches, like `break` in a loop.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
def double(n):
    n * 2
print(double(4))
```

**Options:**
- A) 8
- B) None
- C) 4
- D) An error

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: `n * 2` is worked out, but it is never returned, so 8 is thrown away.
- **B)** Correct: with no `return`, the function gives back `None`, and `print` shows it.
- **C)** Wrong: the function does not return `n` either.
- **D)** Wrong: a function without `return` is allowed. It quietly returns `None`.

---

## <font color='blue'>Topic 3: See Why Three Copies of a Rule Drift Apart</font> `22 min`

> <font color='purple'>**The rule is short. Why not just type it wherever it is needed?**</font>

### <font color='green'>Example: the formula typed three times</font>

> <font color='purple'>**What did the three copies give for 6.4 km and 18 minutes after the rate change?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to spot the difference between the three formula lines before running. Only one says 9.

```python
distance_km = 6.4
minutes = 18
charged = 25 + 9 * distance_km + minutes
receipt = 25 + 8 * distance_km + minutes
payout = (25 + 8 * distance_km + minutes) * 0.8
print(round(charged, 2), round(receipt, 2), round(payout, 2))
```

**Output**

```
100.6 94.2 75.36
```

#### <font color='#c2410c'>Logic Explanation</font>

- **Line 3** The charging code was updated to ₹9 per km.
- **Lines 4 and 5** The receipt and payout copies still use ₹8. Nothing warns you, because each line is valid on its own.
- In a real app these three lines sit in three different files, so a change to one is easy to miss.

### <font color='green'>Extending it: one function, three uses</font>

> <font color='purple'>**What if all three places call the same function?**</font>

```python
def base_fare(distance_km, minutes):
    return 25 + 9 * distance_km + minutes
charged = base_fare(6.4, 18)
receipt = base_fare(6.4, 18)
payout = base_fare(6.4, 18) * 0.8
print(round(charged, 2), round(receipt, 2), round(payout, 2))
```

**Output**

```
100.6 100.6 80.48
```

#### <font color='#c2410c'>Logic Explanation</font>

- The rate lives in one line, line 2. Changing 9 to 10 there changes all three uses at once.
- `base_fare(6.4, 18)` also reads better than the raw formula. The name says what the number means.

| Without functions | With one function |
|:--|:--|
| The rule is typed in every place it is used | The rule is written once and called by name |
| A change must be made in every copy | A change is made in one place |
| A reader must work out what each formula means | The name tells the reader what it does |
| Each copy needs its own testing | Test the function once, and trust every call |

<p align="center"><img src="images/fn_01_copies_vs_function.png" alt="Grouped bar chart for a 6.4 km, 18 minute ride: with three copied formulas, the rider is charged 100.60 rupees, the receipt shows 94.20 and the payout is 75.36; with one function, the receipt matches at 100.60 and the payout is 80.48" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** The minimum fare rises from ₹40 to ₹45. The rule lives in one function that 5 parts of the app call. How many places must change?

**Options:**
- A) One, the function
- B) Five, one for each part that calls it
- C) Six, the function and each call
- D) None, because calls update by themselves

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the calls only use the function's name. The rule itself lives in one place.
- **B)** Wrong: that is what happens when the rule is copied, not called.
- **C)** Wrong: the calls don't contain the number 40, so they don't change.
- **D)** Wrong: someone still has to edit the number once, inside the function.

---

## <font color='blue'>Topic 4: Split the Fare into Small Functions That Work Together</font> `28 min`

> <font color='purple'>**The full fare has a base part, a surge and a minimum. Should one function do all of it?**</font>

A big task is easier to read, test and change when each part is a small function with a clear name. One function can call another, and the result of one can be the input of the next.

### <font color='green'>Example: three small functions</font>

> <font color='purple'>**How do we build ride R001's final fare from small parts?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to work out R001 by hand first: (25 + 57.6 + 18) × 1.2 = 120.72.

```python
def base_fare(distance_km, minutes):
    """Fare before surge: base 25, 9 per km, 1 per minute."""
    return 25 + 9 * distance_km + minutes
def apply_surge(fare, surge):
    return fare * surge
def final_fare(distance_km, minutes, surge=1.0):
    fare = apply_surge(base_fare(distance_km, minutes), surge)
    return max(40, round(fare, 2))
print(final_fare(6.4, 18, 1.2))
```

**Output**

```
120.72
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** A **docstring**: a text line just under `def` that says what the function does. Colab shows it when you hover over the name.
- **Line 7** Python works from the inside out: `base_fare` gives 100.6, then `apply_surge` gives 120.72.
- **Line 8** `max()` returns the larger of its values. This puts the ₹40 minimum in one short line.

### <font color='green'>Extending it: test the edge cases</font>

> <font color='purple'>**Does the same function handle a tiny ride and a long surge ride?**</font>

```python
print(final_fare(0.8, 4))
print(final_fare(12.5, 30, 1.5))
```

**Output**

```
40
251.25
```

#### <font color='#c2410c'>Logic Explanation</font>

- 0.8 km works out to ₹36.20, so `max` returns the ₹40 minimum.
- 12.5 km and 30 minutes gives 167.5, and × 1.5 is 251.25.
- Each small function can be tested on its own, which is how bugs are found quickly.

### <font color='green'>Extending it: reuse in the payout and in a loop</font>

> <font color='purple'>**The payout is 80% of the final fare. Do we write the fare rule again?**</font>

```python
def driver_payout(distance_km, minutes, surge=1.0):
    return round(final_fare(distance_km, minutes, surge) * 0.8, 2)
print(driver_payout(6.4, 18, 1.2))
```

**Output**

```
96.58
```

And a loop from last session, quoting a typical 15-minute ride at three distances:

```python
for d in [2.0, 6.4, 12.5]:
    print(d, "km:", final_fare(d, 15))
```

**Output**

```
2.0 km: 58.0
6.4 km: 97.6
12.5 km: 152.5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Payout** It calls `final_fare`, so the payout always matches the charge, including surge and the minimum.
- **Loop** One call per distance. The loop does the repeating, and the function holds the rule.

### <font color='purple'>Quiz 4</font>

**Question:** Using the three functions above, what does `print(final_fare(1.0, 3, 1.5))` show?

**Options:**
- A) 40
- B) 37
- C) 55.5
- D) 56

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: the fare is above ₹40, so `max` keeps the fare.
- **B)** Wrong: 37 is the base fare before surge, 25 + 9 + 3.
- **C)** Correct: 37 × 1.5 = 55.5.
- **D)** Wrong: `round(fare, 2)` keeps paise. It does not round to a whole rupee.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What changes when the charge, the receipt and the payout all call `final_fare`?**</font>

The mentor ran both versions on all 120 rides in `data/bike_taxi_rides.csv`: the copied formulas, where the receipt and payout still used ₹8 per km, and the one-function version.

### <font color='green'>Outcome</font>

| | Three copied formulas | One `final_fare` function |
|:--|:-:|:-:|
| Places the per-km rate is written | 3 | 1 |
| Total charged to riders | ₹16,630.91 | ₹16,630.91 |
| Total on receipts | ₹15,560.22 | ₹16,630.91 |
| Receipts that don't match the charge | 118 of 120 | 0 |
| Total driver payout | ₹12,448.20 | ₹13,304.74 |
| Drivers underpaid by | ₹856.54 | ₹0 |

<p align="center"><img src="images/fn_02_outcome.png" alt="Two bar charts for 120 rides: receipts total 15,560.22 rupees with copied formulas versus 16,630.91 with one function, which matches the amount charged; driver payouts total 12,448.20 versus 13,304.74" width="900"></p>

> <font color='green'>**Therefore,**</font> the receipts and payouts went wrong because the same rule lived in three places and only one was updated. With one `final_fare` function built from `base_fare` and `apply_surge`, every part of the app calls the same rule. Receipts match the charge to the paisa, and drivers get their full 80%. The only 2 rides that matched before were minimum-fare rides, where both versions gave ₹40.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: the old receipt showed ₹113.04, which is (25 + 8 × 6.4 + 18) × 1.2. The rider paid ₹120.72.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Define a function with parameters and call it | `def name(param, other=default):` stores the steps, and a call `name(value)` runs them. Arguments match by position or by name, and a missing one gives a `TypeError`. |
| Return values from a function and use them | `return` hands a value back and ends the function. Without it, the function returns `None`. Use `print` for people and `return` for code. |
| Why functions make code reusable and readable | One rule in one place: change it once, test it once, and give it a name that explains it. Copies drift apart without any error. |
| Splitting a small task into functions | Build big rules from small, named functions that call each other, and test each one on its own, including the edge cases. |
| **Practical value** | Business rules such as fares, discounts and payouts change often. Keeping each rule in one function makes a rate change a one-line edit and keeps receipts, charges and payouts in step. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
