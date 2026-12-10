# <font color='#1d4ed8'>Lecture Script: From NumPy to Pandas: Series and DataFrames</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Give an array labels, and see why labels matter | Explain how a Pandas Series and DataFrame build on arrays | 26 |
| 2 | Build a small table and look at its parts | Create a DataFrame and understand rows, columns, and the index | 26 |
| 3 | Turn csv rows into a DataFrame, and back | Connect Python list and dictionary knowledge to DataFrame structure | 26 |
| 4 | Inspect the full table, fix its types, and check the targets | Inspect a small DataFrame | 30 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pandas comes pre-installed in Colab. Learners met NumPy arrays last session. This session builds tables from lists and dictionaries; `pd.read_csv()` comes next session. Outputs here are from pandas 3.0, where text columns show the type `str`. On pandas 2.x, the same columns show `object`; everything else is the same.

---

## <font color='blue'>Scenario</font>

SpecHub is a Lenskart-style chain of eyewear stores with 30 stores across six cities. Every Monday, each store's weekly frame sales arrive in one file, and the regional manager's targets sit in another.

| store_code | city | week | frames_sold | revenue_rs |
|:--|:--|:-:|:-:|:-:|
| SH01 | Jaipur | 1 | 95 | 171000 |

> <font color="red">**🎯 Instructor Note**</font> Lenskart is only the setting. Don't say it uses this process or data. The 120 rows in `data/spechub_weekly.csv` (30 stores × 4 weeks) and the 30 targets in `data/spechub_targets.csv` are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

Last month, an intern compared week-4 sales with the targets by copying both columns side by side. The sales file lists stores by code; the targets file lists them by city. Several store managers were told they missed their target when they had not, and others were praised when they had missed.

> <font color='purple'>**How do we keep every number attached to the store it belongs to, so two files can be compared safely?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Two lists of 30 numbers are in different orders. If you subtract them position by position, how many of the 30 results could be wrong?" Options: "None", "1 or 2", "About a third", "Any number of them". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already know lists, dictionaries, the csv module and NumPy arrays. Each new tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `pd.Series()`, `.values`, `.index` | an array with labels |
| 2 | `pd.DataFrame()`, `.shape`, `.columns`, `.index`, `.set_index()` | a table of Series sharing one index |
| 3 | `pd.DataFrame(list_of_dicts)`, `.to_dict("records")`, `.tolist()` | lists and dicts in, lists and dicts out |
| 4 | `.head()`, `.dtypes`, `.astype(int)` | look before you calculate |

---

## <font color='blue'>How: From Arrays to a Labelled Table</font>

```mermaid
flowchart LR
    A["Topic 1<br>Series: labelled array"] --> B["Topic 2<br>DataFrame parts"]
    B --> C["Topic 3<br>From csv rows"]
    C --> D["Topic 4<br>Inspect and compare"]
    D --> E["Closing<br>Right verdicts"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Give an Array Labels, and See Why Labels Matter</font> `26 min`

> <font color='purple'>**What does pandas add to a NumPy array?**</font>

A **Series** is a NumPy array plus an **index**: a label for each value. Arithmetic still works on every value at once, as with arrays.

### <font color='green'>Example: a Series of frame sales</font>

**Predict before running: What will happen?**

```python
import numpy as np, pandas as pd
sold = np.array([96, 74, 131])
s = pd.Series(sold, index=["SH01", "SH02", "SH03"], name="frames_sold")
print(s)
print(s.values, type(s.values).__name__, list(s.index))
print(s["SH03"], (s * 2).tolist())
```

**Output**

```
SH01     96
SH02     74
SH03    131
Name: frames_sold, dtype: int64
[ 96  74 131] ndarray ['SH01', 'SH02', 'SH03']
131 [192, 148, 262]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `pd.Series()` takes the array and a list of labels. `pd` is the standard short name for pandas.
- **Line 5** `.values` is the NumPy array inside; `.index` holds the labels.
- **Line 6** Look up a value by its label, like a dictionary key; `* 2` still doubles every value, like an array.

### <font color='green'>Extending it: two lists in different orders</font>

> <font color='purple'>**The targets arrive in a different order. What happens when we subtract?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to work out SH01's true gap first: 96 sold, target 70, so +26.

```python
target = pd.Series([100, 120, 70], index=["SH02", "SH03", "SH01"])
print("arrays :", sold - target.values)
print("series :", (s - target).to_dict())
```

**Output**

```
arrays : [ -4 -46  61]
series : {'SH01': 26, 'SH02': -26, 'SH03': 11}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Plain arrays subtract by **position**: SH01's sales minus SH02's target. All three answers are wrong.
- **Line 3** Two Series subtract by **label**: pandas lines up SH01 with SH01, whatever the order. This is called **index alignment**.

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
a = pd.Series([5, 7], index=["x", "y"])
b = pd.Series([1, 2], index=["y", "x"])
print((a + b)["x"])
```

**Options:**
- A) 6
- B) 9
- C) 8
- D) 7

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: that adds by position, 5 + 1. Series add by label.
- **B)** Wrong: 7 + 2 is "y" in `a` plus "x" in `b`; labels don't match.
- **C)** Wrong: 7 + 1 is the value for "y".
- **D)** Correct: "x" is 5 in `a` and 2 in `b`, so 5 + 2 = 7.

---

## <font color='blue'>Topic 2: Build a Small Table and Look at Its Parts</font> `26 min`

> <font color='purple'>**How does a whole table fit together?**</font>

A **DataFrame** is a table: several Series, one per column, that share one index for the rows.

### <font color='green'>Example: a DataFrame from a dictionary of lists</font>

**Predict before running: What will happen?**

```python
df = pd.DataFrame({"store_code": ["SH01", "SH02", "SH03"], "city": ["Jaipur", "Kochi", "Surat"],
                   "frames_sold": [96, 74, 131]})
print(df)
print(df.shape, list(df.columns), list(df.index))
```

**Output**

```
  store_code    city  frames_sold
0       SH01  Jaipur           96
1       SH02   Kochi           74
2       SH03   Surat          131
(3, 3) ['store_code', 'city', 'frames_sold'] [0, 1, 2]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Each dictionary key becomes a column name, and each list becomes that column's values.
- **Line 4** `.shape` is (rows, columns). With no index given, pandas numbers the rows 0, 1, 2.

### <font color='green'>Extending it: a meaningful index</font>

> <font color='purple'>**Can rows be labelled by store code instead of 0, 1, 2?**</font>

```python
df = df.set_index("store_code")
print(df)
print(type(df["frames_sold"]).__name__, df["frames_sold"]["SH02"])
```

**Output**

```
              city  frames_sold
store_code                     
SH01        Jaipur           96
SH02         Kochi           74
SH03         Surat          131
Series 74
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.set_index()` moves a column into the index. It returns a new DataFrame, so we save it back to `df`.
- **Line 3** One column of a DataFrame is a Series, labelled by the same index.

| Part | What it is | How to see it |
|:--|:--|:--|
| Row | one record, such as one store | `.index` labels the rows |
| Column | one field, as a Series | `.columns` names them |
| Index | the labels used to line rows up | `.index` |
| Shape | (rows, columns) | `.shape` |

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
t = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6], "c": [7, 8, 9]})
print(t.shape, t["b"].sum())
```

**Options:**
- A) (3, 3) 15
- B) (3, 3) 12
- C) (9,) 15
- D) (3, 3) 6

**Correct Answer:** A

**Explanation:**
- **A)** Correct: 3 rows and 3 columns, and column b is 4 + 5 + 6 = 15.
- **B)** Wrong: 12 is the first row, 1 + 4 + 7; `t["b"]` is the column 4, 5, 6.
- **C)** Wrong: a DataFrame's shape has two numbers, rows and columns.
- **D)** Wrong: 6 is the last value of column b, not its sum.

---

## <font color='blue'>Topic 3: Turn csv Rows into a DataFrame, and Back</font> `26 min`

> <font color='purple'>**We already read csv files into lists of dictionaries. How does that connect to a DataFrame?**</font>

### <font color='green'>Example: list of dictionaries to DataFrame</font>

**Predict before running: What will happen?**

```python
import csv
rows = list(csv.DictReader(open("spechub_weekly.csv", encoding="utf-8")))
print(type(rows).__name__, len(rows), rows[0])
sales = pd.DataFrame(rows)
print(sales.shape)
print(sales.head(3))
```

**Output**

```
list 120 {'store_code': 'SH01', 'city': 'Jaipur', 'week': '1', 'frames_sold': '95', 'revenue_rs': '171000'}
(120, 5)
  store_code     city week frames_sold revenue_rs
0       SH01   Jaipur    1          95     171000
1       SH02  Lucknow    1         162     388800
2       SH03    Kochi    1          89     160200
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** The csv module gives a list with one dictionary per row, the way we have read files so far.
- **Line 4** `pd.DataFrame(rows)` turns it into a table: each dictionary becomes a row, and the keys become columns.
- **Line 6** `.head(3)` shows the first 3 rows.

### <font color='green'>Extending it: and back again</font>

> <font color='purple'>**Can we get our lists and dictionaries back out?**</font>

```python
print(sales.to_dict("records")[0] == rows[0])
cols = {c: sales[c].tolist() for c in sales.columns}
print(list(cols), cols["store_code"][:3])
```

**Output**

```
True
['store_code', 'city', 'week', 'frames_sold', 'revenue_rs'] ['SH01', 'SH02', 'SH03']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.to_dict("records")` gives back a list of dictionaries, one per row, identical to what the csv module read.
- **Line 2** A dictionary of lists, one list per column, built with `.tolist()`: the same shape we passed in Topic 2.

| You know | In pandas |
|:--|:--|
| A list of values | a Series (with an index) |
| A dictionary of lists | a DataFrame, one key per column |
| A list of dictionaries | a DataFrame, one dictionary per row |
| A dictionary key lookup | a label lookup in the index |

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
data = [{"name": "Asha", "age": 31}, {"name": "Ravi", "age": 28}]
d = pd.DataFrame(data)
print(d.shape, d.columns.tolist())
```

**Options:**
- A) (2, 2) ['Asha', 'Ravi']
- B) (2, 2) ['name', 'age']
- C) (4,) ['name', 'age']
- D) (2, 1) ['name']

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: the dictionary keys become the columns, not the values.
- **B)** Correct: 2 dictionaries give 2 rows, and 2 keys give 2 columns.
- **C)** Wrong: a DataFrame's shape has a row count and a column count.
- **D)** Wrong: both keys become columns.

---

## <font color='blue'>Topic 4: Inspect the Full Table, Fix Its Types, and Check the Targets</font> `30 min`

> <font color='purple'>**Is the table ready to calculate with?**</font>

To **inspect** a DataFrame means to look at its shape, a few rows and each column's type **before** calculating.

### <font color='green'>Example: column types</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask: "What should the total frames sold across all 120 rows look like?"

```python
print(sales.dtypes.astype(str).to_dict())
total = sales["frames_sold"].sum()
print(type(total).__name__, repr(total[:12]), "...")
```

**Output**

```
{'store_code': 'str', 'city': 'str', 'week': 'str', 'frames_sold': 'str', 'revenue_rs': 'str'}
str '951628912067' ...
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.dtypes` gives each column's type. Every column is text, because the csv module reads everything as strings.
- **Line 2** Summing text **joins** the strings: "95" + "162" + "89" + ... No error appears, so this mistake is easy to miss without inspecting.

### <font color='green'>Extending it: fix the types</font>

```python
for c in ["week", "frames_sold", "revenue_rs"]:
    sales[c] = sales[c].astype(int)
print(sales.dtypes.astype(str).to_dict())
print(sales["frames_sold"].sum(), sales.shape)
```

**Output**

```
{'store_code': 'str', 'city': 'str', 'week': 'int64', 'frames_sold': 'int64', 'revenue_rs': 'int64'}
12031 (120, 5)
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `.astype(int)` converts a whole column to whole numbers, then we save it back.
- **Line 4** The total is now a number: 12,031 frames over 4 weeks.

### <font color='green'>Extending it: week 4 against the targets</font>

> <font color='purple'>**Now the intern's comparison, done both ways. How many stores missed target?**</font>

> <font color="red">**🎯 Instructor Note**</font> `sales[sales["week"] == 4]` keeps only week-4 rows. Filtering is taught properly two sessions from now; here, read it as "rows where week is 4".

```python
targets = pd.DataFrame(list(csv.DictReader(open("spechub_targets.csv", encoding="utf-8"))))
targets["week4_target"] = targets["week4_target"].astype(int)
w4 = sales[sales["week"] == 4]
print(list(w4["store_code"][:3]), list(targets["store_code"][:3]))
by_pos = w4["frames_sold"].values - targets["week4_target"].values
by_label = w4.set_index("store_code")["frames_sold"] - targets.set_index("store_code")["week4_target"]
print("missed target, by position:", (by_pos < 0).sum(), "| by label:", (by_label < 0).sum())
```

**Output**

```
['SH01', 'SH02', 'SH03'] ['SH10', 'SH22', 'SH04']
missed target, by position: 14 | by label: 15
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** The two files are in different orders: sales by store code, targets by city.
- **Line 5** The intern's method: subtract by position, as plain arrays.
- **Line 6** Index both by `store_code`, so pandas lines up each store with its own target.
- The two counts, 14 and 15, look close. The next block checks whether they name the same stores.

```python
wrong = (by_pos < 0) != (by_label.reindex(w4["store_code"]).values < 0)
print(wrong.sum(), "of 30 stores get the wrong hit/miss verdict when matched by position")
print(sorted(by_label[by_label < 0].index))
```

**Output**

```
13 of 30 stores get the wrong hit/miss verdict when matched by position
['SH02', 'SH03', 'SH05', 'SH06', 'SH08', 'SH10', 'SH11', 'SH15', 'SH22', 'SH23', 'SH24', 'SH25', 'SH27', 'SH29', 'SH30']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.reindex()` puts the label-matched results in the same store order as `w4`, so the two verdicts can be compared store by store.
- 13 of the 30 stores get the wrong verdict when matched by position. Similar totals hid very different lists.
- **Line 3** The 15 stores that truly missed their week-4 target.

<p align="center"><img src="images/pandas_01_targets.png" alt="Bar chart of week-4 frames minus target for 30 stores, matched by store code: 15 below target in red, 15 at or above in green; triangles mark 13 stores whose verdict flips if matched by position" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
s4 = pd.Series([10, 20, 30], index=["p", "q", "r"])
print(s4.index[1], s4.values.sum(), s4["r"])
```

**Options:**
- A) 20 60 30
- B) q 60 30
- C) p 60 r
- D) q 30 30

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: `.index[1]` is the second **label**, not the second value.
- **B)** Correct: the second label is "q", the values add to 60, and label "r" holds 30.
- **C)** Wrong: position 1 is the second label, "q"; and `s4["r"]` returns the value.
- **D)** Wrong: `.values.sum()` adds all three values.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What does the regional manager get this Monday?**</font>

### <font color='green'>Outcome</font>

| | Intern's method (by position) | Pandas (by label) |
|:--|:-:|:-:|
| Stores counted as below target | 14 | 15 |
| Stores with the wrong verdict | 13 of 30 | 0 |
| Total frames before fixing types | text "951628912067..." | |
| Total frames after `.astype(int)` | | 12,031 |

> <font color='green'>**Therefore,**</font> copying two columns side by side gave 13 of 30 stores the wrong verdict, because the files were in different orders. A Series keeps every number attached to its store code, so subtracting the targets lines up each store with its own target. Inspecting the table first also caught a column of numbers stored as text. The manager now gets the right list: 15 stores below their week-4 target.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "Any number of them". In this file, 13 of the 30 verdicts were wrong.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Series and DataFrames build on arrays | A Series is an array plus an index; a DataFrame is Series sharing one index. Arithmetic lines up by label. |
| Rows, columns and the index | `.shape`, `.columns`, `.index`; `.set_index()` makes a column the row labels. |
| Lists and dictionaries to DataFrames | A dict of lists gives columns; a list of dicts gives rows; `.to_dict("records")` and `.tolist()` go back. |
| Inspecting a DataFrame | Check `.head()` and `.dtypes` before calculating; fix text numbers with `.astype(int)`. |
| **Practical value** | A weekly target check that wrongly judged 13 of 30 stores now gives every store the right verdict. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
