# <font color='#1d4ed8'>Lecture Script: NumPy Foundations: Arrays and Vectorised Operations</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | See how an array behaves differently from a list | Explain what a NumPy array is and how it differs from a list | 22 |
| 2 | Build arrays from the price file and pick out values | Create and index arrays | 28 |
| 3 | Discount every price in one line, and test four discounts at once | Apply vectorised operations and broadcasting for fast computation | 34 |
| 4 | Work out the weekly margin, and time it against a loop | Compute a metric across an array efficiently | 24 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> NumPy comes pre-installed in Colab. Learners know lists, loops, functions and the csv module; this is their first library for numbers. The timing block in Topic 4 prints True/False comparisons rather than seconds, because exact times differ on every machine.

---

## <font color='blue'>Scenario</font>

FreshCart is a BigBasket-style online grocery store. Before its Diwali sale, the pricing team receives one instruction from the marketing head: "Flat 10% off everything." The team has 120 products to reprice.

| sku | product | category | mrp | cost | units_week |
|:--|:--|:--|:-:|:-:|:-:|
| FC3001 | Toor dal 1kg (B) | Staples | 190 | 171 | 95 |
| FC3002 | Basmati rice 5kg (A) | Staples | 740 | 674 | 123 |

> <font color="red">**🎯 Instructor Note**</font> BigBasket is only the setting. Don't say it uses this process or data. The 120 products in `data/freshcart_prices.csv` are invented for teaching. The letters (A) to (D) after each product stand for four brands. `cost` is what FreshCart pays the supplier; `units_week` is units sold in a normal week.

---

## <font color='blue'>Problem Statement</font>

On some products FreshCart earns only a thin margin. A flat 10% cut could push those prices below what FreshCart paid, and every unit sold would then lose money. Checking 120 products by hand, then trying 15% or 20% if marketing asks, takes the team most of a day.

> <font color='purple'>**How do we reprice 120 products, check every one against its cost, and compare several discounts, in a few lines of code?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "With a flat 10% off, how many of the 120 products do you expect to sell below cost?" Options: "None", "1 to 10", "11 to 30", "More than 30". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already know lists, loops, list comprehensions and the csv module. Each new tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `np.array()`, `.dtype` | a row of numbers of one type |
| 2 | `.shape`, indexing `[0]`, `[-1]`, slicing `[:5]`, `.argmax()` | find values by position |
| 3 | arithmetic on whole arrays, `<`, boolean masks, broadcasting, `np.maximum()` | change and test every value at once |
| 4 | `.sum()`, `np.isclose()`, `np.tile()` | one number from a whole array, quickly |

---

## <font color='blue'>How: From Price File to Sale Prices</font>

```mermaid
flowchart LR
    A["Topic 1<br>Array vs list"] --> B["Topic 2<br>Build and index"]
    B --> C["Topic 3<br>Vectorise and broadcast"]
    C --> D["Topic 4<br>Margin and speed"]
    D --> E["Closing<br>Sale prices"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: See How an Array Behaves Differently from a List</font> `22 min`

> <font color='purple'>**What happens when we multiply a list of prices by 2?**</font>

### <font color='green'>Example: a list</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Most learners expect doubled prices. Let them commit to an answer first.

```python
prices = [560, 400, 230]
print(prices * 2)
print([p * 2 for p in prices])
```

**Output**

```
[560, 400, 230, 560, 400, 230]
[1120, 800, 460]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** For a list, `* 2` means "repeat the list twice", not "double each number".
- **Line 3** To double each price, a list needs a loop, here written as a list comprehension.

### <font color='green'>Extending it: an array</font>

> <font color='purple'>**What does NumPy do with the same numbers?**</font>

A **NumPy array** is a row of values that all share one type, stored together, so arithmetic applies to every value at once.

```python
import numpy as np
arr = np.array([560, 400, 230])
print(arr * 2, type(arr).__name__, arr.dtype)
print(np.array([560, "400", 230]))
```

**Output**

```
[1120  800  460] ndarray int64
['560' '400' '230']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `np` is the standard short name for NumPy.
- **Line 3** `* 2` now doubles every value. `ndarray` is the array's type, and `int64` (`.dtype`) says every value is a 64-bit integer.
- **Line 4** One string turns the whole array into strings (the quotes show it). An array holds one type, so mixed data must be cleaned first.

| | Python list | NumPy array |
|:--|:--|:--|
| Types inside | any mix | one type for all values |
| `* 2` | repeats the list | doubles every value |
| Arithmetic on every value | needs a loop | one expression |
| Speed on large data | slow | fast (Topic 4) |

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
a = np.array([10, 20, 30])
print(a + 1, [10, 20, 30] + [1])
```

**Options:**
- A) [11 21 31] [11, 21, 31]
- B) [10 20 30 1] [10, 20, 30, 1]
- C) [11 21 31] [10, 20, 30, 1]
- D) An error, because a list can't be added to a number

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: `+` on two lists joins them; it does not add to each value.
- **B)** Wrong: `+ 1` on an array adds 1 to every value.
- **C)** Correct: the array adds 1 to each value; the two lists are joined into one list.
- **D)** Wrong: the code adds a list to a list, which is allowed.

---

## <font color='blue'>Topic 2: Build Arrays from the Price File and Pick Out Values</font> `28 min`

> <font color='purple'>**How do we get 120 prices into arrays, and find one product's numbers?**</font>

### <font color='green'>Example: one array per column</font>

```python
import csv
rows = list(csv.DictReader(open("freshcart_prices.csv", encoding="utf-8")))
mrp = np.array([int(r["mrp"]) for r in rows])
cost = np.array([int(r["cost"]) for r in rows])
units = np.array([int(r["units_week"]) for r in rows])
product = np.array([r["product"] for r in rows])
print(mrp.shape, mrp.dtype, product.dtype)
```

**Output**

```
(120,) int64 <U22
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3 to 6** Each column becomes its own array. Position 0 in every array is the same product, so the arrays stay lined up.
- **Line 7** `.shape` is `(120,)`: one dimension with 120 values. `<U22` means text of up to 22 characters.

### <font color='green'>Extending it: indexing and slicing</font>

> <font color='purple'>**How do we read one product, the last product, or the first five?**</font>

**Predict before running: What will happen?**

```python
print(mrp[0], mrp[-1], mrp[:5])
print(product[0], "| costs", cost[0], "| sells", units[0], "a week")
i = mrp.argmax()
print("most expensive:", i, product[i], mrp[i])
```

**Output**

```
190 200 [190 740 480  55 170]
Toor dal 1kg (B) | costs 171 | sells 95 a week
most expensive: 1 Basmati rice 5kg (A) 740
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Indexing and slicing work as they do for lists: `[0]` first, `[-1]` last, `[:5]` the first five.
- **Line 2** The same position in each array gives one product's details.
- **Line 3** `.argmax()` returns the **position** of the largest value, which we then use to index the other arrays.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
x = np.array([5, 15, 25, 35, 45])
print(x[1:4], x[-2])
```

**Options:**
- A) [15 25 35] 35
- B) [5 15 25] 35
- C) [15 25 35 45] 45
- D) [15 25 35] 45

**Correct Answer:** A

**Explanation:**
- **A)** Correct: `[1:4]` takes positions 1, 2 and 3, and `[-2]` is the second from the end.
- **B)** Wrong: slicing starts at position 1, not 0.
- **C)** Wrong: the stop position 4 is not included.
- **D)** Wrong: `[-1]` would be 45; `[-2]` is 35.

---

## <font color='blue'>Topic 3: Discount Every Price in One Line, and Test Four Discounts at Once</font> `34 min`

> <font color='purple'>**How many products would a flat 10% put below cost?**</font>

A **vectorised operation** applies to every value in an array at once, with no loop in your code. A comparison such as `price < cost` gives a **boolean mask**: an array of True and False, one per product.

### <font color='green'>Example: the flat 10% discount</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Before running, remind learners of their poll answers.

```python
price = mrp * 0.90
print(price[:5])
below = price < cost
print(below[:5], below.sum(), "items below cost")
print(product[below][:4])
```

**Output**

```
[171.  666.  432.   49.5 153. ]
[False  True False False False] 15 items below cost
['Basmati rice 5kg (A)' 'Cheese slices 200g (B)' 'Basmati rice 5kg (C)'
 'Poha 500g (C)']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** One line computes 120 sale prices. Multiplying by 0.90 makes the values decimals.
- **Line 3** Compare 120 prices with 120 costs, position by position.
- **Line 4** `.sum()` counts the True values, because True counts as 1: 15 products would sell at a loss.
- **Line 5** Using the mask as an index keeps only the products where it is True.
- Toor dal's sale price, 171, equals its cost exactly, so it is not below cost; it earns nothing.

### <font color='green'>Extending it: broadcasting four discounts at once</font>

> <font color='purple'>**Marketing may ask for 5%, 15% or 20% instead. Can we test them all in one line?**</font>

**Broadcasting** is NumPy's rule for arithmetic between arrays of different shapes: a column of 4 discounts and a row of 120 prices combine into a 4 × 120 table.

```python
d = np.array([[0.05], [0.10], [0.15], [0.20]])
grid = mrp * (1 - d)
print(d.shape, mrp.shape, "->", grid.shape)
print("items below cost at 5/10/15/20% off:", (grid < cost).sum(axis=1))
```

**Output**

```
(4, 1) (120,) -> (4, 120)
items below cost at 5/10/15/20% off: [ 0 15 34 57]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Double brackets make a column: 4 rows, 1 column.
- **Line 2** Each discount row is applied to all 120 prices, giving 4 rows of 120 sale prices.
- **Line 4** `cost` is broadcast across all 4 rows; `.sum(axis=1)` counts along each row, one count per discount.
- At 5% no product goes below cost; at 20%, 57 of the 120 would.

### <font color='green'>Extending it: a cost floor</font>

> <font color='purple'>**Can we keep "10% off" but never go below cost?**</font>

```python
safe = np.maximum(mrp * 0.90, cost)
print((safe < cost).sum(), "below cost;", (safe > mrp * 0.90).sum(), "prices held at cost")
```

**Output**

```
0 below cost; 15 prices held at cost
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `np.maximum(a, b)` takes the larger of the two values at each position: the sale price, or the cost if the sale price is lower.
- **Line 2** No product sells below cost; the 15 thin-margin products are held at their cost price.

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
m = np.array([[1], [2]]) * np.array([10, 20, 30])
print(m.shape, m[1])
```

**Options:**
- A) (3, 2) [20 40 60]
- B) (2, 3) [10 20 30]
- C) An error, because the shapes are different
- D) (2, 3) [20 40 60]

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: the column has 2 rows and the row has 3 values, so the shape is (2, 3).
- **B)** Wrong: `m[1]` is the second row, which is 2 × each value.
- **C)** Wrong: a (2, 1) column and a (3,) row broadcast to (2, 3).
- **D)** Correct: row 0 is 1 × [10 20 30] and row 1 is 2 × [10 20 30].

---

## <font color='blue'>Topic 4: Work Out the Weekly Margin, and Time It Against a Loop</font> `24 min`

> <font color='purple'>**What does each plan cost FreshCart per week?**</font>

A **metric** is one number that sums up a whole array, such as total weekly margin: the sum over products of (price − cost) × units sold.

### <font color='green'>Example: margin under each plan</font>

**Predict before running: What will happen?**

```python
now = ((mrp - cost) * units).sum()
flat = ((price - cost) * units).sum()
floor = ((safe - cost) * units).sum()
print(f"margin per week: now Rs {now:,.0f} | flat 10% Rs {flat:,.0f} | 10% with floor Rs {floor:,.0f}")
```

**Output**

```
margin per week: now Rs 327,608 | flat 10% Rs 168,096 | 10% with floor Rs 171,398
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Three arrays combine position by position, then `.sum()` adds the 120 results.
- **Line 4** `:,.0f` prints with thousands separators and no decimals.
- The floor earns Rs 3,302 a week more than the flat cut, because no product sells at a loss. This assumes each product sells its normal weekly units.

<p align="center"><img src="images/numpy_01_discount.png" alt="Left: products priced below cost for flat discounts of 5, 10, 15 and 20 percent: 0, 15, 34, 57. Right: weekly margin with no discount Rs 327,608, flat 10% Rs 168,096, 10% with cost floor Rs 171,398" width="900"></p>

### <font color='green'>Extending it: the same metric with a loop</font>

> <font color='purple'>**Does a plain loop give the same answer?**</font>

```python
total = 0
for m_, c_, u_ in zip(mrp, cost, units):
    total += (max(m_ * 0.90, c_) - c_) * u_
print(round(total), round(floor), np.isclose(total, floor))
```

**Output**

```
171398 171398 True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `zip()` walks the three arrays together, one product at a time.
- **Line 4** `np.isclose()` compares two decimal numbers while allowing for tiny rounding differences.

### <font color='green'>Extending it: which is faster?</font>

> <font color='purple'>**With 1.2 million rows, as in a year of orders, does the difference matter?**</font>

```python
import time
big_m, big_c, big_u = np.tile(mrp, 10_000), np.tile(cost, 10_000), np.tile(units, 10_000)
t = time.perf_counter(); v = ((np.maximum(big_m * 0.9, big_c) - big_c) * big_u).sum(); tv = time.perf_counter() - t
t = time.perf_counter(); s = sum((max(a * 0.9, b) - b) * c for a, b, c in zip(big_m, big_c, big_u)); tl = time.perf_counter() - t
print(len(big_m), "rows | same answer:", np.isclose(v, s), "| vectorised faster:", tv < tl, "| at least 10x:", tl / tv > 10)
```

**Output**

```
1200000 rows | same answer: True | vectorised faster: True | at least 10x: True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `np.tile()` repeats each array 10,000 times, making 1.2 million rows for a speed test.
- **Line 3** `time.perf_counter()` reads a precise clock; the difference is the time taken.
- **Line 5** Both give the same total, and the vectorised line is more than 10 times faster.

> <font color="red">**🎯 Instructor Note**</font> To show actual times, run `print(round(tv, 3), round(tl, 3))` on your machine. Expect hundredths of a second for NumPy against whole seconds for the loop.

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
u = np.array([2, 0, 3]); p = np.array([50, 80, 10])
print((u * p).sum(), (u > 0).sum())
```

**Options:**
- A) 140 3
- B) 130 2
- C) 130 3
- D) 5 2

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: 0 × 80 adds nothing, so the total is 100 + 0 + 30 = 130.
- **B)** Correct: the revenue is 130, and 2 values in `u` are above 0.
- **C)** Wrong: `u > 0` is False for the 0, so the count is 2.
- **D)** Wrong: 5 is the sum of `u` alone, before multiplying.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What do we send back to the marketing head?**</font>

### <font color='green'>Outcome</font>

| Plan | Products below cost | Margin per week |
|:--|:-:|:-:|
| No discount | 0 | Rs 327,608 |
| Flat 10% off everything | 15 | Rs 168,096 |
| 10% off, never below cost | 0 | Rs 171,398 |
| Flat 15% (if asked) | 34 | not recommended |
| Flat 20% (if asked) | 57 | not recommended |

> <font color='green'>**Therefore,**</font> a flat 10% would have sold 15 products below cost. With arrays, one line repriced all 120 products, one comparison found the loss-makers, and one broadcast line tested four discounts at once. The recommendation is 10% off with a cost floor: no product sells at a loss, and the weekly margin is Rs 3,302 higher than the flat cut. The same code runs over 1.2 million rows more than 10 times faster than a loop.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "11 to 30". The answer was 15.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Array vs list | An array holds one type, and arithmetic applies to every value; on a list, `*` and `+` repeat or join. |
| Creating and indexing arrays | `np.array()` from a list; index and slice as with lists; `.argmax()` gives a position. |
| Vectorised operations and broadcasting | Whole-array arithmetic and comparisons need no loop; a column and a row broadcast into a table. |
| Computing a metric efficiently | Combine arrays, then `.sum()`; the result matches a loop and runs far faster on large data. |
| **Practical value** | A repricing check that took most of a day now takes a few lines, and it caught 15 loss-making prices before the sale. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
