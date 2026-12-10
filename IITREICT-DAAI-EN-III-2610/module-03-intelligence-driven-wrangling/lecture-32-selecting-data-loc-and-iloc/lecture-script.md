# <font color='#1d4ed8'>Lecture Script: Selecting Data: loc and iloc</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | See that a hotel's ID and its row position are different things | Distinguish label-based from position-based selection, building on Python list indexing | 24 |
| 2 | Pick hotels and columns by their labels | Select rows and columns by label with loc | 26 |
| 3 | Pick rows and columns by their positions | Select rows and columns by position with iloc | 24 |
| 4 | Filter with conditions, then take the exact slice the customer needs | Filter rows with a boolean condition; Retrieve a targeted slice from a real dataset | 34 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> This session has five learning objectives, so Topic 4 covers two: boolean filtering and retrieving a targeted slice. Learners know list indexing, slicing, DataFrames, `read_csv()` and `.head()`.

---

## <font color='blue'>Scenario</font>

TripNest is a MakeMyTrip-style travel booking site. Its support team answers customer calls using a table of 120 partner hotels, each with a fixed hotel ID.

| hotel_id | name | city | stars | price_night | rating | free_cancel |
|:--|:--|:--|:-:|:-:|:-:|:-:|
| 1002 | Hill Resort | Goa | 4 | 6350 | 4.5 | No |

> <font color="red">**🎯 Instructor Note**</font> MakeMyTrip is only the setting. Don't say it uses this process or data. The 120 hotels in `data/tripnest_hotels.csv` are invented for teaching. Hotel IDs run from 1002 to 1191 with gaps, because hotels that left the platform kept their IDs retired.

---

## <font color='blue'>Problem Statement</font>

A customer called about "hotel 1007". The support agent typed `df.iloc[1007]`, got an error, then tried `df.iloc[7]` and read out the details of a hotel in Udaipur. The customer's booking was in Goa.

The same afternoon, a family asked for Goa hotels under ₹5,000 a night, rated 4.0 or above, with free cancellation. The agent scrolled through the table by eye for twenty minutes.

> <font color='purple'>**How do we pick exactly the rows and columns we mean, by ID, by position or by condition?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "In a table whose row labels are hotel IDs, does `iloc[7]` give hotel 1007?" Options: "Yes, always", "Only if IDs start at 1000 with no gaps", "No, never", "Not sure". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already know list indexing and slicing, DataFrames, the index and `read_csv()`. Each new tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `read_csv(index_col=...)`, `.loc[]`, `.iloc[]` | label vs position |
| 2 | `.loc[rows, columns]`, lists of labels, label slices | select by name |
| 3 | `.iloc[rows, columns]`, negative positions, slices | select by place |
| 4 | boolean masks, `&`, `.loc[mask, columns]` | select by condition |

---

## <font color='blue'>How: From Hotel ID to the Family's Shortlist</font>

```mermaid
flowchart LR
    A["Topic 1<br>Label vs position"] --> B["Topic 2<br>loc by label"]
    B --> C["Topic 3<br>iloc by position"]
    C --> D["Topic 4<br>Filter and slice"]
    D --> E["Closing<br>Right hotel, right list"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: See That a Hotel's ID and Its Row Position Are Different Things</font> `24 min`

> <font color='purple'>**What did the agent do wrong with hotel 1007?**</font>

### <font color='green'>Example: list indexing, as you know it</font>

```python
names = ["Hill Resort", "Sea Stay", "Pine Inn", "Lake Lodge"]
print(names[2], names[-1], names[1:3])
```

**Output**

```
Pine Inn Lake Lodge ['Sea Stay', 'Pine Inn']
```

#### <font color='#c2410c'>Code Explanation</font>

- A list has only **positions**: 0, 1, 2 ... A slice `[1:3]` stops before position 3.
- A DataFrame has positions **and** labels (its index). pandas gives one tool for each.

### <font color='green'>Extending it: the hotels table, indexed by ID</font>

```python
import pandas as pd
pd.set_option("display.width", 120); pd.set_option("display.max_columns", 10)
df = pd.read_csv("tripnest_hotels.csv", index_col="hotel_id")
print(df.shape, df.index[:8].tolist())
print(df.head(3))
```

**Output**

```
(120, 6) [1002, 1003, 1004, 1007, 1008, 1011, 1012, 1013]
                        name     city  stars  price_night  rating free_cancel
hotel_id                                                                     
1002             Hill Resort      Goa      4         6350     4.5          No
1003      Heritage Residency  Udaipur      2         4100     3.3         Yes
1004          Sand Residency  Udaipur      2         3500     3.5         Yes
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `index_col="hotel_id"` makes the hotel ID the row label while reading.
- **Line 4** The IDs have gaps (1005, 1006, 1009, 1010 are missing), so an ID does not match a position.

### <font color='green'>Extending it: `loc` vs `iloc` for "hotel 1007"</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask: "Which hotel will each line give?"

```python
print("loc[1007]:", df.loc[1007, "name"], df.loc[1007, "city"])
print("iloc[7]  :", df.iloc[7]["name"], df.iloc[7]["city"], "| its label is", df.index[7])
```

**Output**

```
loc[1007]: Hill Inn Goa
iloc[7]  : Heritage Resort Udaipur | its label is 1013
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.loc[]` selects by **label**: the row whose ID is 1007. This is the customer's hotel.
- **Line 2** `.iloc[]` selects by **position**: the 8th row (position 7), which happens to be hotel 1013. This is what the agent read out.

| | `.loc[]` | `.iloc[]` |
|:--|:--|:--|
| Selects by | label (index value, column name) | position (0, 1, 2 ...) |
| Slice end | **included** | excluded, like a list |
| Use when | you know the ID or the column name | you want "the first 5" or "the last row" |

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
s = pd.Series(["a", "b", "c"], index=[10, 20, 30])
print(s.loc[20], s.iloc[2])
```

**Options:**
- A) b c
- B) c b
- C) b b
- D) An error, because 20 is not a position

**Correct Answer:** A

**Explanation:**
- **A)** Correct: label 20 holds "b", and position 2 holds "c".
- **B)** Wrong: the two lookups are the other way round.
- **C)** Wrong: position 2 is the third value, "c".
- **D)** Wrong: `.loc[]` looks up labels, and 20 is a label.

---

## <font color='blue'>Topic 2: Pick Hotels and Columns by Their Labels</font> `26 min`

> <font color='purple'>**How do we get several hotels and only the columns we need?**</font>

`.loc[rows, columns]` takes row labels first, then column names. Each part can be one label, a list of labels or a slice.

### <font color='green'>Example: lists and slices of labels</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask: "Will the slice `1002:1008` include hotel 1008?"

```python
print(df.loc[[1002, 1007], ["name", "city", "price_night"]])
print(df.loc[1002:1008, "name":"stars"])
```

**Output**

```
                 name city  price_night
hotel_id                               
1002      Hill Resort  Goa         6350
1007         Hill Inn  Goa         3950
                        name     city  stars
hotel_id                                    
1002             Hill Resort      Goa      4
1003      Heritage Residency  Udaipur      2
1004          Sand Residency  Udaipur      2
1007                Hill Inn      Goa      2
1008               Pine Stay   Jaipur      4
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** A list of IDs and a list of column names: exactly those rows and columns.
- **Line 2** A label slice **includes** both ends: hotel 1008 and the `stars` column are in. It also takes every label in between, here only those that exist.

### <font color='green'>Extending it: an ID that doesn't exist</font>

```python
try:
    df.loc[1010]
except KeyError as e:
    print("KeyError:", e, "| 1010 in index:", 1010 in df.index)
```

**Output**

```
KeyError: 1010 | 1010 in index: False
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Hotel 1010 left the platform, so the label doesn't exist and `.loc[]` raises `KeyError`, as a dictionary does for a missing key.
- **Line 4** `in df.index` checks a label before looking it up.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
t = pd.DataFrame({"v": [5, 6, 7, 8]}, index=[1, 2, 3, 4])
print(t.loc[2:3, "v"].tolist(), t.iloc[2:3, 0].tolist())
```

**Options:**
- A) [6] [7]
- B) [6, 7] [7, 8]
- C) [7, 8] [7]
- D) [6, 7] [7]

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: a `.loc[]` slice includes its end label, 3.
- **B)** Wrong: an `.iloc[]` slice stops before position 3.
- **C)** Wrong: labels 2 and 3 hold 6 and 7.
- **D)** Correct: labels 2 to 3 give [6, 7]; positions 2 up to 3 give only position 2, [7].

---

## <font color='blue'>Topic 3: Pick Rows and Columns by Their Positions</font> `24 min`

> <font color='purple'>**When is position the right choice?**</font>

`.iloc[rows, columns]` uses positions for both parts, exactly like list indexing: start at 0, negative numbers count from the end, and slices stop before the end.

### <font color='green'>Example: first rows, last row, chosen columns</font>

**Predict before running: What will happen?**

```python
print(df.iloc[:3, :2])
print(df.iloc[[0, -1], [0, 1, 3]])
```

**Output**

```
                        name     city
hotel_id                             
1002             Hill Resort      Goa
1003      Heritage Residency  Udaipur
1004          Sand Residency  Udaipur
                 name    city  price_night
hotel_id                                  
1002      Hill Resort     Goa         6350
1191       Pine Villa  Manali         5300
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** The first 3 rows and the first 2 columns, by position.
- **Line 2** Positions 0 and -1 are the first and last rows; columns 0, 1 and 3 are name, city and price_night.
- The labels still show on the left, but `.iloc[]` ignores them when selecting.

### <font color='green'>Extending it: the agent's first attempt</font>

```python
try:
    df.iloc[1007]
except IndexError as e:
    print("IndexError:", e, "| rows:", len(df))
```

**Output**

```
IndexError: single positional indexer is out-of-bounds | rows: 120
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** There are only 120 positions (0 to 119), so position 1007 doesn't exist.
- The error was a clue that 1007 is a **label**. Switching to `iloc[7]` made the code run but gave the wrong hotel, which is worse than an error.

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
u = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]}, index=["x", "y", "z"])
print(u.iloc[-1, 0], u.loc["x", "b"])
```

**Options:**
- A) 6 1
- B) 3 4
- C) 1 4
- D) 3 6

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: column position 0 is "a", so the last row gives 3.
- **B)** Correct: the last row, first column is 3; row "x", column "b" is 4.
- **C)** Wrong: -1 is the last row, not the first.
- **D)** Wrong: `u.loc["x", "b"]` is the first row of column b, 4.

---

## <font color='blue'>Topic 4: Filter with Conditions, then Take the Exact Slice the Customer Needs</font> `34 min`

> <font color='purple'>**Which hotels meet all four of the family's conditions?**</font>

A **boolean mask** is a Series of True and False, one per row. Passing it to `.loc[]` keeps only the True rows. `&` means "and"; each condition needs its own brackets.

### <font color='green'>Example: build the conditions step by step</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to guess how many of the 120 hotels survive all four conditions.

```python
goa = df["city"] == "Goa"
print(type(goa).__name__, goa.head(3).tolist(), goa.sum())
step2 = goa & (df["price_night"] <= 5000)
step3 = step2 & (df["rating"] >= 4.0)
step4 = step3 & (df["free_cancel"] == "Yes")
print("Goa:", goa.sum(), "| <= Rs 5,000:", step2.sum(), "| rating 4.0+:", step3.sum(), "| free cancel:", step4.sum())
```

**Output**

```
Series [True, False, False] 29
Goa: 29 | <= Rs 5,000: 12 | rating 4.0+: 2 | free cancel: 1
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** One comparison gives one True or False per hotel; `.sum()` counts the Trues.
- **Lines 3 to 5** `&` combines conditions: a row stays True only if every condition is True.
- In Goa, most hotels under ₹5,000 have 2 or 3 stars and lower ratings, so the list shrinks fast.

<p align="center"><img src="images/select_01_funnel.png" alt="Bar chart of hotels left after each condition: all 120, Goa 29, under Rs 5,000 12, rating 4.0 or above 2, free cancellation 1, Palm Palace" width="900"></p>

### <font color='green'>Extending it: the targeted slice</font>

> <font color='purple'>**What does the agent read out to the family?**</font>

```python
print(df.loc[step3, ["name", "stars", "price_night", "rating", "free_cancel"]])
```

**Output**

```
                 name  stars  price_night  rating free_cancel
hotel_id                                                     
1142         Sea Stay      4         4350     4.4          No
1173      Palm Palace      4         4450     4.3         Yes
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** A mask for the rows and a list of names for the columns: only what the family needs.
- Showing the 2 hotels from `step3` lets the agent offer a choice: Palm Palace meets every condition, and Sea Stay is ₹100 cheaper but has no free cancellation.

### <font color='green'>Extending it: positions change after a filter, labels don't</font>

> <font color='purple'>**Is position 2 of the Goa table the same hotel as position 2 of the full table?**</font>

```python
g = df.loc[goa]
print(g.shape, g.index[:3].tolist())
print("position 2: full table", df.index[2], "| Goa table", g.index[2])
print("label 1037:", df.loc[1037, "name"], "|", g.loc[1037, "name"])
```

**Output**

```
(29, 6) [1002, 1007, 1037]
position 2: full table 1004 | Goa table 1037
label 1037: Pine Inn | Pine Inn
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** The filtered table keeps the original hotel IDs as labels.
- **Line 3** Positions are renumbered from 0 after filtering, so position 2 is a different hotel in each table.
- **Line 4** Label 1037 is the same hotel in both. When you mean a specific hotel, use its label.

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
w = pd.DataFrame({"p": [300, 900, 450]}, index=[7, 8, 9])
print(w.loc[w["p"] > 400].index.tolist())
```

**Options:**
- A) [1, 2]
- B) [900, 450]
- C) [8]
- D) [8, 9]

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: those are positions; the filtered rows keep their labels.
- **B)** Wrong: `.index` gives the labels, not the values.
- **C)** Wrong: 450 is also above 400.
- **D)** Correct: rows labelled 8 and 9 have values above 400.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What does the support team do differently now?**</font>

### <font color='green'>Outcome</font>

| Request | Wrong way | Right way | Result |
|:--|:--|:--|:--|
| "Hotel 1007" | `df.iloc[7]` | `df.loc[1007]` | Hill Inn, Goa (not Heritage Resort, Udaipur) |
| Hotel 1010 | silent guess | `1010 in df.index` first | ID retired; tell the customer |
| Family's brief | 20 minutes of scrolling | 4 conditions with `&`, then `.loc[mask, columns]` | Palm Palace (1173); Sea Stay as an option |

> <font color='green'>**Therefore,**</font> the customer heard about the wrong hotel because a label was used as a position. With `.loc[]` for IDs and column names, `.iloc[]` only for "first", "last" or "top N", and boolean masks for conditions, the agent finds hotel 1007 correctly and turns the family's four conditions into one shortlist in seconds: Palm Palace in Goa at ₹4,450 a night, rated 4.3, with free cancellation.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "Only if IDs start at 1000 with no gaps", which this table does not.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Label vs position | Lists have positions only; a DataFrame has labels too. `.loc[]` uses labels, `.iloc[]` uses positions. |
| Selecting with loc | `.loc[rows, columns]` by ID and name; label slices include the end; a missing label raises `KeyError`. |
| Selecting with iloc | `.iloc[rows, columns]` like list indexing: from 0, negatives from the end, slices exclude the end. |
| Filtering with a condition | A comparison gives a True/False mask; combine with `&` (each part in brackets); `.loc[mask]` keeps the True rows. |
| A targeted slice | `.loc[mask, list_of_columns]` returns only the rows and columns a question needs. |
| **Practical value** | Support agents find the right hotel by ID and answer a four-part request in seconds. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
