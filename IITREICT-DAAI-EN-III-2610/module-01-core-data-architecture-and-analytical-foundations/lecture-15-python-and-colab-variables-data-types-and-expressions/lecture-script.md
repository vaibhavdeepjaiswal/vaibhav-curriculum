# <font color='#1d4ed8'>Lecture Script: Python and Colab: Variables, Data Types, and Expressions</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Open a notebook and run the first cells | Work in a Google Colab notebook and run Python code | 20 |
| 2 | Store one order as named values | Use variables and the core data types: int, float, string, and boolean | 26 |
| 3 | Work out a bill and test the free-delivery rule | Build expressions with arithmetic and comparison operators | 28 |
| 4 | Fix amounts that arrive as text, and check every result | Convert between types and avoid common beginner errors; Print and inspect results to check your work | 34 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Topic 4 gets the most time because learners see four new errors and a quiet mistake that gives no error. Ask learners to type every cell in their own notebook. Don't paste code for them.
> All outputs below come from a real Python 3 run. For an error, Colab shows a longer traceback. The script shows only its last line, which is the part learners should read first.

---

## <font color='blue'>Scenario</font>

It is a Monday morning at a Zepto-style 10-minute grocery app. Let's call it QuickCart. The pricing team has one simple rule:

| Rule | Value |
|:--|:--|
| Free delivery | cart value of ₹199 or more |
| Delivery fee | ₹30 when the cart is below ₹199 |

Each order in the export has six fields: `order_id`, `customer`, `city`, `items`, `cart_value` and `is_member`. Four orders matter today:

| order_id | customer | city | items | cart_value | is_member |
|:-:|:--|:--|:-:|:-:|:-:|
| 1012 | Rohan | Pune | 2 | 95 | No |
| 1047 | Ananya | Bengaluru | 3 | 249.5 | Yes |
| 1063 | Kabir | Mumbai | 4 | 199 | No |
| 1088 | Meera | Delhi | 9 | 1000 | Yes |

> <font color="red">**🎯 Instructor Note**</font> Zepto is only the setting. Don't say it uses this data. The 120 orders in `data/quickcart_orders.csv` are invented for teaching. Learners type values by hand today. Reading files comes later in the course.

---

## <font color='blue'>Problem Statement</font>

An analyst copied the four orders from the export into a notebook. Every value came across as text, so the check was written as `cart_value >= "199"`. It ran without any error.

The same check was later run on all 120 orders. It gave free delivery to 75 orders, which is the right count, so nobody looked closer. Then the complaints came in. Rohan's ₹95 cart had got free delivery. Meera's ₹1,000 cart, one of the five biggest orders that day, had been charged ₹30.

> <font color='purple'>**How can a check run without an error and still give the wrong answer, and how do we catch it before customers do?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "The amounts are stored as text. Order 1012 is "95" and order 1088 is "1000". Which order passes `cart_value >= "199"`?" Options: only 1012, only 1088, both, neither. Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

All of this is new, and each tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Google Colab, code cell, text cell, `Shift + Enter`, `print()`, `#` comment | a notebook in the browser where each cell runs Python and shows the result below it |
| 2 | `=`, variable names, `int`, `float`, `str`, `bool`, `type()` | give a value a name and see what kind of value it is |
| 3 | `+ - * / // % **`, `>= > <= < == !=` | do maths with values, and ask yes-or-no questions about them |
| 4 | `int()`, `float()`, `str()`, `bool()`, `round()`, `print()` with labels | turn one type into another, read errors, and print values with their types to check the work |

---

## <font color='blue'>How: Walking Through the Free-Delivery Check</font>

```mermaid
flowchart LR
    A["Topic 1<br>Open Colab and run cells"] --> B["Topic 2<br>Store one order"]
    B --> C["Topic 3<br>Bill and the 199 rule"]
    C --> D["Topic 4<br>Fix text amounts and check"]
    D --> E["Closing<br>Draft versus fixed"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Open a Notebook and Run the First Cells</font> `20 min`

> <font color='purple'>**Where do we write Python, and how do we see what it does?**</font>

In Spreadsheets for Analysts you typed a formula into a cell and the answer appeared there. A Colab notebook works the same way. You type Python into a cell, run it, and the answer appears under the cell.

Open it like this:

| Action | Where |
|:--|:--|
| Open Colab | colab.research.google.com, signed in with a Google account |
| New notebook | File → New notebook. It is saved to your Google Drive. |
| Add a code cell or a text cell | `+ Code` and `+ Text` at the top |
| Run a cell | `Shift + Enter`, or the play button on the left of the cell |
| Start fresh | Runtime → Restart session. This clears every stored value. |

### <font color='green'>Example: the first two lines</font>

> <font color='purple'>**What does a cell show when we run it?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: the text line, then 279.5. Ask why the quotes don't appear in the output. Answer: quotes only mark where the text starts and ends.

```python
print("QuickCart order 1047")
print(249.5 + 30)
```

**Output**

```
QuickCart order 1047
279.5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `print()` shows whatever is inside the brackets. Text goes inside quotes.
- **Line 2** No quotes, so Python works out the sum first and then shows 279.5. That is Ananya's cart plus a ₹30 fee.
- After a run, a number such as `[1]` appears to the left of the cell. It is the order in which cells were run.

> <font color='green'>**Result**</font> One cell can hold any number of lines. They run from top to bottom.

### <font color='green'>Extending it: a cell shows its last line by itself</font>

> <font color='purple'>**What if we leave out `print()`?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners how many numbers will appear. Most will say two.

```python
249.5 + 30
249.5 - 30
```

**Output**

```
219.5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Python works it out, but nothing shows it.
- **Line 2** Colab shows the value of the last line of a cell on its own. So only 219.5 appears.
- Use `print()` for every value you want to see. Don't rely on the last line.

### <font color='green'>Extending it: the order you run cells in matters</font>

> <font color='purple'>**A learner runs the second cell before the first. What happens?**</font>

Cell 1 holds `delivery_fee = 30`. Cell 2 is below, and it is run first:

```python
# delivery fee in rupees
print(delivery_fee)
```

**Output** (last line of the error)

```
NameError: name 'delivery_fee' is not defined
```

Now run Cell 1, then Cell 2 again:

```python
delivery_fee = 30
print(delivery_fee)
```

**Output**

```
30
```

#### <font color='#c2410c'>Logic Explanation</font>

- A line that starts with `#` is a **comment**. Python skips it. It is a note for people.
- Colab remembers only the cells that have been run, in the order they were run. Where a cell sits on the page doesn't matter.
- A `NameError` means "I have never seen this name". First check that the cell that creates it has run.
- If the notebook gets confusing, use Runtime → Restart session, then Runtime → Run all.

### <font color='purple'>Quiz 1</font>

**Question:** A cell holds these three lines. What does Colab show when it runs?

```python
print(120 + 30)
120 * 2
120 - 20
```

**Options:**
- A) 150, 240 and 100
- B) 150 and 100
- C) 100 only
- D) 150 only

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: the middle line is not printed and is not the last line, so 240 never appears.
- **B)** Correct: `print()` shows 150, and Colab shows the last line, 100, by itself.
- **C)** Wrong: `print()` always shows its value, even when it is not on the last line.
- **D)** Wrong: Colab also shows the value of the last line.

---

## <font color='blue'>Topic 2: Store One Order as Named Values</font> `26 min`

> <font color='purple'>**Typing 249.5 again and again is slow and easy to get wrong. How do we give a value a name?**</font>

In SELECT Basics every column had a type, such as `INT` or `VARCHAR`. Python values have types too. A **variable** is a name that points to a value. `=` means "store the value on the right under the name on the left". It does not mean "is equal to".

### <font color='green'>Example: order 1047 in four variables</font>

> <font color='purple'>**What type is each field of Ananya's order?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask for a guess for each line before running. Common slip: `cart_value` is a whole number. It is 249.5, so it is a float.

```python
order_id = 1047
customer = "Ananya"
cart_value = 249.5
is_member = True
print(type(order_id))
print(type(customer))
print(type(cart_value))
print(type(is_member))
```

**Output**

```
<class 'int'>
<class 'str'>
<class 'float'>
<class 'bool'>
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 4** Four variables, one per field. Nothing is shown, because storing a value prints nothing.
- **Lines 5 to 8** `type()` tells you the kind of value a name holds.

| Type | Meaning | From order 1047 |
|:--|:--|:--|
| `int` | whole number | `order_id = 1047` |
| `float` | number with a decimal point | `cart_value = 249.5` |
| `str` | text, written inside quotes | `customer = "Ananya"` |
| `bool` | `True` or `False`, with a capital letter and no quotes | `is_member = True` |

> <font color='green'>**Result**</font> One order, four types. The type decides what Python can do with the value.

### <font color='green'>Extending it: a variable can change</font>

> <font color='purple'>**Ananya adds a ₹45 loaf of bread. How do we update the order?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask what `cart_value = cart_value + 45` means. Expected: take the old value, add 45, and store the answer under the same name.

```python
cart_value = 249.5
items = 3
cart_value = cart_value + 45
items = items + 1
print(cart_value)
print(items)
```

**Output**

```
294.5
4
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 and 2** The starting values.
- **Line 3** Python works out the right side first (249.5 + 45), then stores 294.5 under `cart_value`. The old value is gone.
- **Line 4** The same idea for `items`. A float plus an int gives a float, and an int plus an int gives an int.

### <font color='green'>Extending it: quotes change the type</font>

> <font color='purple'>**Is "249.5" the same as 249.5?**</font>

> <font color="red">**🎯 Instructor Note**</font> This is the key line for the Problem Statement. Pause after line 2 and ask learners to say the type out loud.

```python
print(type(249.5))
print(type("249.5"))
print(type(True))
print(type("True"))
print(type(1047))
print(type(1047.0))
```

**Output**

```
<class 'float'>
<class 'str'>
<class 'bool'>
<class 'str'>
<class 'int'>
<class 'float'>
```

#### <font color='#c2410c'>Logic Explanation</font>

- Anything inside quotes is text, even if it looks like a number or a yes-or-no answer.
- `1047.0` is a float because it has a decimal point, even though its value is a whole number.
- Values copied from forms, files and exports often arrive as text. That is exactly what happened to the analyst.

### <font color='green'>Extending it: names follow rules</font>

> <font color='purple'>**Can we call a variable anything we like?**</font>

```python
customer = "Ananya"
print(Customer)
```

**Output** (last line of the error)

```
NameError: name 'Customer' is not defined
```

#### <font color='#c2410c'>Logic Explanation</font>

- Names are case-sensitive. `customer` and `Customer` are two different names.
- Allowed: letters, digits and `_`, with no spaces. A name can't start with a digit. `2nd_item = 45` stops with `SyntaxError: invalid decimal literal`.
- Use lowercase words joined by `_`, such as `cart_value` and `delivery_fee`. The name should say what it holds.

> <font color="red">**🎯 Instructor Note**</font> Newer Python versions add a hint to this error, such as `Did you mean: 'customer'?`. Point to the hint if learners see it.

### <font color='purple'>Quiz 2</font>

**Question:** After `delivery_fee = "30"`, what does `print(type(delivery_fee))` show?

**Options:**
- A) `<class 'int'>`
- B) `<class 'float'>`
- C) `<class 'bool'>`
- D) `<class 'str'>`

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: 30 looks like a whole number, but the quotes make it text.
- **B)** Wrong: there is no decimal point, and the quotes make it text anyway.
- **C)** Wrong: only `True` and `False` without quotes are booleans.
- **D)** Correct: anything inside quotes is a string.

---

## <font color='blue'>Topic 3: Work Out a Bill and Test the Free-Delivery Rule</font> `28 min`

> <font color='purple'>**We have values with names. How do we do maths with them, and ask whether a cart crosses ₹199?**</font>

An **expression** is anything Python can work out to a single value, such as `2 * 32 + 185.5` or `cart_value >= 199`. In Filtering: WHERE and Operators you wrote conditions such as `amount >= 199`. Python uses the same signs, with one change you will see below.

### <font color='green'>Example: Ananya's bill from her items</font>

> <font color='purple'>**Ananya bought 2 packets of milk at ₹32 and one block of paneer at ₹185.50. What is her cart value?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: 249.5. Ask whether Python adds first or multiplies first. Answer: it multiplies first, the same as in maths class.

```python
milk_price = 32
milk_qty = 2
paneer_price = 185.5
cart_value = milk_price * milk_qty + paneer_price
print(cart_value)
```

**Output**

```
249.5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** Each price and quantity gets a name, so the formula reads like the bill.
- **Line 4** `*` runs before `+`: 32 × 2 = 64, then 64 + 185.5 = 249.5.
- **Line 5** The result matches order 1047 in the export.

### <font color='green'>Extending it: brackets change the order</font>

> <font color='purple'>**What is the average of Rohan's ₹95 cart and Meera's ₹1,000 cart?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask which line gives the true average. Expected: the second, 547.5.

```python
print(95 + 1000 / 2)
print((95 + 1000) / 2)
```

**Output**

```
595.0
547.5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `/` runs first: 1000 / 2 = 500, then 95 + 500 = 595. Python ran the line without complaint, but it is not the average.
- **Line 2** Brackets run first: 1095 / 2 = 547.5.
- When in doubt, add brackets. They cost nothing and make the order clear.

### <font color='green'>Extending it: three kinds of division</font>

> <font color='purple'>**A rider packs 10 items into bags that hold 4 each. How many full bags, and how many items are left?**</font>

```python
items = 10
print(items / 4)
print(items // 4)
print(items % 4)
print(10 / 5)
print(2 ** 3)
```

**Output**

```
2.5
2
2
2.0
8
```

#### <font color='#c2410c'>Code Explanation</font>

| Operator | Name | Here |
|:-:|:--|:--|
| `/` | division, always gives a float | 10 / 4 = 2.5, and even 10 / 5 = 2.0 |
| `//` | floor division, the whole part only | 2 full bags |
| `%` | remainder | 2 items left over |
| `**` | power | 2 ** 3 = 8 |

`+`, `-` and `*` work as in maths. Order: brackets, then `**`, then `*`, `/`, `//` and `%`, then `+` and `-`.

### <font color='green'>Extending it: comparisons give True or False</font>

> <font color='purple'>**Does each cart get free delivery?**</font>

> <font color="red">**🎯 Instructor Note**</font> Stop at line 4 and ask about Kabir's cart of exactly ₹199. Expected: `>=` gives True and `>` gives False. The rule says "₹199 or more", so `>=` is right.

```python
cart_value = 249.5
print(cart_value >= 199)
print(95 >= 199)
print(199 >= 199)
print(199 > 199)
print(cart_value == 249.5)
print(cart_value != 249.5)
```

**Output**

```
True
False
True
False
True
False
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2 to 5** `>=`, `>`, `<=` and `<` compare two numbers and give a bool.
- **Lines 6 and 7** `==` asks "are these equal?" and `!=` asks "are these different?".
- This is the one change from SQL: in SQL `WHERE amount = 199` tests for equality. In Python, a single `=` stores a value, so equality needs two: `==`.

### <font color='green'>Extending it: store the answer in a variable</font>

> <font color='purple'>**Can we keep the yes-or-no answer for later?**</font>

```python
cart_value = 249.5
free_delivery = cart_value >= 199
print(free_delivery)
print(type(free_delivery))
```

**Output**

```
True
<class 'bool'>
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** The right side is an expression that gives `True`. The variable `free_delivery` stores it.
- **Line 4** A comparison always gives a `bool`. This is the value the free-delivery rule needs.

<p align="center"><img src="images/py_01_free_delivery_check.png" alt="Bar chart of four cart values against a dashed line at 199 rupees: order 1012 at 95 is False; order 1063 at 199, order 1047 at 249.5 and order 1088 at 1000 are True" width="900"></p>

> <font color='green'>**Result**</font> When the values are numbers, the rule works for all four orders, including Kabir's ₹199 at the edge.

### <font color='purple'>Quiz 3</font>

**Question:** A cart has a ₹40 item and two ₹30 items. What does `print(40 + 2 * 30)` show?

**Options:**
- A) 100
- B) 1260
- C) 72
- D) 100.0

**Correct Answer:** A

**Explanation:**
- **A)** Correct: `*` runs first, 2 × 30 = 60, then 40 + 60 = 100.
- **B)** Wrong: this adds first, (40 + 2) × 30. That needs brackets.
- **C)** Wrong: this treats `*` as `+`, giving 40 + 2 + 30.
- **D)** Wrong: there is no `/` and no float, so the answer stays an int.

---

## <font color='blue'>Topic 4: Fix Amounts That Arrive as Text, and Check Every Result</font> `34 min`

> <font color='purple'>**The rule works on numbers. What happens when the amounts arrive as text, as they did for the analyst?**</font>

### <font color='green'>Example: the analyst's check, on text</font>

> <font color='purple'>**What does `cart_value >= "199"` say for Rohan and for Meera?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Take guesses from the poll again. Expected: True for "95" and False for "1000", the opposite of the rule.

```python
cart_value = "95"
print(cart_value >= "199")
big_order = "1000"
print(big_order >= "199")
```

**Output**

```
True
False
```

#### <font color='#c2410c'>Logic Explanation</font>

- Text is compared one character at a time, left to right, like words in a dictionary. It is not compared by value.
- "95" against "199": the first characters are "9" and "1". "9" comes after "1", so the answer is True.
- "1000" against "199": "1" equals "1". Then "0" comes before "9", so the answer is False.
- No error appears, which is why this mistake is dangerous.

### <font color='green'>Extending it: convert first, then compare</font>

> <font color='purple'>**How do we turn the text "95" into the number 95?**</font>

```python
cart_value = "95"
amount = float(cart_value)
print(amount, type(amount))
print(amount >= 199)
print(float("1000") >= 199)
```

**Output**

```
95.0 <class 'float'>
False
True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `float()` turns text into a float. Use it for money, because amounts such as 249.5 have decimals.
- **Line 3** `print()` can show several values in one line. Here it shows the value and its type.
- **Lines 4 and 5** Now both orders follow the rule: Rohan pays the fee, and Meera gets free delivery.

| Function | Turns into | Example |
|:--|:--|:--|
| `int()` | whole number | `int("3")` gives 3 |
| `float()` | decimal number | `float("249.5")` gives 249.5 |
| `str()` | text | `str(1047)` gives "1047" |
| `bool()` | True or False | see the next example |

### <font color='green'>Extending it: an error, and a quiet mistake</font>

> <font color='purple'>**The export also gives `items` as text. What happens when we do maths with it?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask for a guess on line 2 before running. Most learners expect 6.

```python
items = "3"
print(items * 2)
print(int(items) * 2)
print(items + 1)
```

**Output** (two lines, then the last line of the error)

```
33
6
TypeError: can only concatenate str (not "int") to str
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Text times a number repeats the text: "3" twice is "33". There is no error, so this is the quiet mistake.
- **Line 3** Convert first, then multiply: 3 × 2 = 6.
- **Line 4** Text plus a number is not allowed. A `TypeError` means two values of the wrong types met in one expression.
- The lines above the error still ran. Python stops at the first error.

### <font color='green'>Extending it: when conversion fails</font>

> <font color='purple'>**Can every piece of text become a number?**</font>

```python
print(float("249.5"))
print(int(float("249.5")))
print(int("249.5"))
```

**Output** (two lines, then the last line of the error)

```
249.5
249
ValueError: invalid literal for int() with base 10: '249.5'
```

A second case, where the export kept the rupee sign:

```python
print(float("₹249.5"))
```

**Output** (last line of the error)

```
ValueError: could not convert string to float: '₹249.5'
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `int()` of a float drops the decimal part. It does not round, so 249.5 becomes 249 and 50 paise are lost.
- **Line 3** `int()` can't read text that has a decimal point. A `ValueError` means the type was right but this text can't become a number.
- `float()` fails on "₹249.5" because ₹ is not part of a number. Remove the sign before converting.

### <font color='green'>Extending it: the yes-or-no column</font>

> <font color='purple'>**`is_member` arrives as the text "No". Does `bool()` turn it into False?**</font>

> <font color="red">**🎯 Instructor Note**</font> Most learners expect False on line 2. Let them commit to a guess first.

```python
is_member = "No"
print(bool(is_member))
print(bool(""))
print(is_member == "Yes")
print("Order " + str(1047) + " is ready")
```

**Output**

```
True
False
False
Order 1047 is ready
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `bool()` of any text that is not empty gives True, even "No". It does not read the word.
- **Line 3** Only empty text, `""`, gives False.
- **Line 4** The right way is a comparison: `is_member == "Yes"` gives False for Rohan.
- **Line 5** `str()` turns 1047 into text, so it can be joined to other text with `+`.

### <font color='green'>Extending it: print with labels and types to check your work</font>

> <font color='purple'>**How would the analyst have caught the mistake before running it on 120 orders?**</font>

```python
cart_value = "249.5"
print("cart_value:", cart_value, type(cart_value))
amount = float(cart_value)
print("amount:", amount, type(amount))
print("free delivery:", amount >= 199)
```

**Output**

```
cart_value: 249.5 <class 'str'>
amount: 249.5 <class 'float'>
free delivery: True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2 and 4** Both lines print 249.5. `print()` hides the quotes, so only `type()` shows that the first one is text.
- A label such as `"amount:"` tells you which value is which when a cell prints several lines.
- Check the edges by hand: does ₹199 give True and ₹95 give False? Do this before you trust a rule.

### <font color='green'>Extending it: float results that look odd</font>

> <font color='purple'>**What is the average price per item in Ananya's 3-item cart?**</font>

```python
avg_price = 249.5 / 3
print(avg_price)
print(round(avg_price, 2))
print(0.1 + 0.2)
print(round(0.1 + 0.2, 2))
```

**Output**

```
83.16666666666667
83.17
0.30000000000000004
0.3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** `round(value, 2)` keeps 2 decimal places, which suits rupees and paise.
- **Line 4** Computers store most decimals with a tiny error, so 0.1 + 0.2 is not exactly 0.3. This is normal, and it is not a bug in your code.
- Round when you show money. Don't use `==` to test two floats that came from arithmetic.

### <font color='purple'>Quiz 4</font>

**Question:** What does `print("3" + "4")` show?

**Options:**
- A) 7
- B) `TypeError`
- C) 34
- D) 7.0

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: both values are text, so `+` joins them instead of adding.
- **B)** Wrong: text plus text is allowed. Only text plus a number gives a `TypeError`.
- **C)** Correct: `+` joins two pieces of text, "3" and "4", into "34".
- **D)** Wrong: no float is involved, and nothing is added as a number.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**Does the fixed check get all four orders right?**</font>

Each line runs the analyst's text check and the fixed number check side by side.

```python
print("95" >= "199", float("95") >= 199)
print("199" >= "199", float("199") >= 199)
print("249.5" >= "199", float("249.5") >= 199)
print("1000" >= "199", float("1000") >= 199)
```

**Output**

```
True False
True True
True True
False True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Rohan, ₹95: the text check says free and the number check says pay ₹30. The number check is right.
- **Lines 2 and 3** Kabir and Ananya: both checks agree, which is why the draft looked fine.
- **Line 4** Meera, ₹1,000: the text check charged her. The number check gives free delivery.

### <font color='green'>Outcome</font>

The mentor ran both checks on all 120 orders in `data/quickcart_orders.csv`:

| | Text check (draft) | Number check (fixed) |
|:--|:-:|:-:|
| How `cart_value` is compared | as text, `>= "199"` | as a float, `float(cart_value) >= 199` |
| Orders given free delivery | 75 | 75 |
| Carts under ₹100 given free delivery | 5 | 0 |
| Carts of ₹1,000 or more charged ₹30 | 5 | 0 |
| Wrong decisions | 10 | 0 |

<p align="center"><img src="images/py_02_outcome.png" alt="Two bar charts comparing the text check with the number check over 120 orders: both give free delivery to 75 orders; the text check makes 5 wrong free deliveries and 5 wrong fees, and the number check makes none" width="900"></p>

> <font color='green'>**Therefore,**</font> the check ran without an error because comparing text with text is allowed in Python. It compared characters, not amounts. Converting with `float()` before comparing fixes all 10 wrong decisions. The matching count of 75 hid the problem. Printing each value with `type()` would have shown `<class 'str'>` at once.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: only order 1012 passes. "95" starts with "9", which comes after "1". "1000" fails because its second character, "0", comes before "9".

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Work in a Google Colab notebook and run Python code | Run a cell with `Shift + Enter`. Colab shows the last line by itself, so use `print()` for everything else. Cells run in the order you run them, so a `NameError` often means a cell above was skipped. |
| Variables and the core data types | `=` stores a value under a name. `int` is a whole number, `float` has a decimal point, `str` is anything in quotes, and `bool` is `True` or `False`. |
| Expressions with arithmetic and comparison operators | `*` and `/` run before `+` and `-`, and brackets run first of all. `/` always gives a float. Comparisons give a bool, and equality is `==`. |
| Converting types and avoiding beginner errors | Convert text with `float()` or `int()` before doing maths or comparing. Text compares letter by letter. `bool("No")` is True. Read the last line of an error: `NameError`, `TypeError`, `ValueError`. |
| Printing and inspecting results | Print values with a label and their `type()`, check an edge such as ₹199 by hand, and round money with `round(value, 2)`. |
| **Practical value** | Every value an analyst reads from a form, file or export should be type-checked before it is used. One `type()` check here would have stopped a ₹30 fee on the five biggest orders and free delivery on five carts under ₹100. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
