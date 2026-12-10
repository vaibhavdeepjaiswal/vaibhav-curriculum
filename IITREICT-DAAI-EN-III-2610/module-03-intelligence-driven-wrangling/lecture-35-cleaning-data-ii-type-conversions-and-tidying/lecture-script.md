# <font color='#1d4ed8'>Lecture Script: Cleaning Data II: Type Conversions and Tidying</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Turn text amounts, quantities and dates into real numbers and dates | Convert columns to the correct data types | 30 |
| 2 | Bring 19 spellings of five states, and mixed flags, into one form | Fix inconsistent formatting and text issues | 30 |
| 3 | Give columns short, clear names in a sensible order | Rename and reorganise columns for clarity | 22 |
| 4 | Answer the returns question on the cleaned file | Prepare a messy real dataset for analysis | 26 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Learners know `read_csv()`, `.astype()`, `.value_counts()`, masks, `.map()` with a dictionary and missing-value handling. Outputs are from pandas 3.0. On pandas 2.x, text columns show `object` instead of `str`, dates show `datetime64[ns]` instead of `datetime64[us]`, and some error messages are worded differently. The counts are the same.

---

## <font color='blue'>Scenario</font>

ShopMitra is a Meesho-style reseller app: small sellers share products on WhatsApp and orders ship across India. The operations team downloads two months of orders as a CSV built from several seller forms.

| Order ID | Order Date | Customer State | Amount (Rs) | Qty | Payment Mode | Returned? |
|:--|:--|:--|:--|:--|:--|:--|
| MS-90100 | 31-10-2026 | TN | Rs. 799 | 1 | cod | No |

> <font color="red">**🎯 Instructor Note**</font> Meesho is only the setting. Don't say it uses this process or data. The 120 orders in `data/shopmitra_orders.csv` are invented for teaching. The header " Order Date" really has a leading space in the file.

---

## <font color='blue'>Problem Statement</font>

The operations head wants to know whether cash-on-delivery (COD) orders are returned more often than prepaid ones. A quick count on the raw file found 26 COD orders and 12 returns out of 120, so the team concluded that COD is rare and returns are few. Then the sum of the amount column failed.

> <font color='purple'>**What must change in this file before the returns question can be answered?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "How many ways can one seller form write 'Maharashtra'?" Options: "1", "2 or 3", "4 or 5", "More than 5". Give learners 30 seconds to respond in chat. Reveal the answer in Topic 2.

---

## <font color='blue'>What We Will Use</font>

You already know `.astype()`, `.value_counts()`, `.map()` and masks. Each new tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `.str.replace(regex=True)`, `.astype(int)`, `pd.to_datetime(format=...)` | text to numbers and dates |
| 2 | `.str.strip()`, `.str.lower()`, `.map(dict)`, `.str[0]` | one spelling per value |
| 3 | `.rename(columns=...)`, column lists | short names, sensible order |
| 4 | masks on clean columns, `.to_csv()` | answer and save |

---

## <font color='blue'>How: From Seller Forms to an Analysis-Ready Table</font>

```mermaid
flowchart LR
    A["Topic 1<br>Fix types"] --> B["Topic 2<br>Fix text"]
    B --> C["Topic 3<br>Rename and order"]
    C --> D["Topic 4<br>Answer and save"]
    D --> E["Closing<br>COD returns"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Turn Text Amounts, Quantities and Dates into Real Numbers and Dates</font> `30 min`

> <font color='purple'>**Why did the sum of amounts fail?**</font>

### <font color='green'>Example: everything is text</font>

```python
import pandas as pd
pd.set_option("display.width", 120); pd.set_option("display.max_columns", 10)
raw = pd.read_csv("shopmitra_orders.csv")
df = raw.copy()
print(df.shape, df.columns.tolist())
print(df.dtypes.astype(str).to_dict())
```

**Output**

```
(120, 7) ['Order ID', ' Order Date', 'Customer State', 'Amount (Rs)', 'Qty', 'Payment Mode', 'Returned?']
{'Order ID': 'str', ' Order Date': 'str', 'Customer State': 'str', 'Amount (Rs)': 'str', 'Qty': 'str', 'Payment Mode': 'str', 'Returned?': 'str'}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `.copy()` keeps `raw` untouched so we can compare before and after.
- **Line 6** All 7 columns are text (`str`), even the amount and quantity.
- Note the column name `' Order Date'` with a leading space.

### <font color='green'>Extending it: why `astype(int)` fails</font>

**Predict before running: What will happen?**

```python
print(df["Amount (Rs)"].head(5).tolist())
try:
    df["Amount (Rs)"].astype(int)
except ValueError as e:
    print("ValueError:", e)
```

**Output**

```
['Rs. 799', 'Rs. 599', '₹ 2198', '₹1,347', '₹899']
ValueError: invalid literal for int() with base 10: 'Rs. 799'
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Amounts arrive as "Rs. 799", "₹ 2198" and "₹1,347": currency signs, spaces and commas.
- **Line 3** `.astype(int)` can only convert text that is already a plain number.

### <font color='green'>Extending it: clean, then convert</font>

```python
df["Amount (Rs)"] = df["Amount (Rs)"].str.replace(r"[^0-9]", "", regex=True).astype(int)
df["Qty"] = df["Qty"].str.replace(" pcs", "").astype(int)
print(df["Amount (Rs)"].sum(), df["Qty"].sum(), df[["Amount (Rs)", "Qty"]].dtypes.astype(str).to_dict())
```

**Output**

```
167980 220 {'Amount (Rs)': 'int64', 'Qty': 'int64'}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `r"[^0-9]"` is a pattern meaning "any character that is not a digit". With `regex=True`, every such character is removed, so "Rs. 799" becomes "799". Then `.astype(int)` works.
- **Line 2** Some quantities say "2 pcs"; removing " pcs" leaves the number.
- **Line 3** Total sales are ₹1,67,980 for 220 items. Both columns are now `int64`.

> <font color="red">**🎯 Instructor Note**</font> The "remove every non-digit" pattern is safe here because amounts are whole rupees. For prices with paise, such as "₹12.50", it would remove the decimal point; that case needs `r"[^0-9.]"`.

### <font color='green'>Extending it: dates</font>

> <font color='purple'>**Is "03-11-2026" 3 November or 11 March?**</font>

```python
try:
    df["Order Date"]
except KeyError as e:
    print("KeyError:", e)
df[" Order Date"] = pd.to_datetime(df[" Order Date"], format="%d-%m-%Y")
print(df[" Order Date"].min().date(), df[" Order Date"].max().date(), df[" Order Date"].dt.month.value_counts().sort_index().to_dict())
```

**Output**

```
KeyError: 'Order Date'
2026-10-01 2026-11-30 {10: 58, 11: 62}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** The obvious name fails: the real name has a leading space. Topic 3 fixes the names.
- **Line 4** `pd.to_datetime()` turns text into dates. `format="%d-%m-%Y"` says day, then month, then year, so "03-11-2026" is 3 November.
- **Line 5** The `.dt` accessor reads parts of a date. All orders fall in October and November 2026, as expected: the conversion is correct.

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
s = pd.Series(["₹1,299", "Rs. 450", "75"])
print(s.str.replace(r"[^0-9]", "", regex=True).astype(int).sum())
```

**Options:**
- A) An error, because of the "₹"
- B) 1,29945075
- C) 1824
- D) 525

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: the pattern removes "₹" before converting.
- **B)** Wrong: the values become numbers first, so they are added, not joined.
- **C)** Correct: 1299 + 450 + 75 = 1824.
- **D)** Wrong: the comma is removed too, so "₹1,299" becomes 1299, not 1.

---

## <font color='blue'>Topic 2: Bring 19 Spellings of Five States, and Mixed Flags, into One Form</font> `30 min`

> <font color='purple'>**Why did the raw count find only 38 Maharashtra orders?**</font>

### <font color='green'>Example: the state column</font>

**Predict before running: What will happen?**

```python
print(df["Customer State"].nunique(), "different spellings")
print(df["Customer State"].value_counts().head(8).to_dict())
```

**Output**

```
19 different spellings
{'Maharashtra': 38, 'Uttar Pradesh': 15, 'Gujarat': 11, 'Tamil Nadu': 8, 'Karnataka': 7, 'uttar pradesh': 6, 'maharashtra': 5, 'Maharastra': 4}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.nunique()` counts different values: 19 for five states.
- Maharashtra alone is written 5 ways: "Maharashtra", "maharashtra", "Maharashtra " (trailing space), "MH" and "Maharastra" (a typo).

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: 5 ways in this file.

### <font color='green'>Extending it: strip, lower, then map</font>

```python
fix = {"maharashtra": "Maharashtra", "mh": "Maharashtra", "maharastra": "Maharashtra",
       "karnataka": "Karnataka", "ka": "Karnataka", "tamil nadu": "Tamil Nadu", "tamilnadu": "Tamil Nadu",
       "tn": "Tamil Nadu", "gujarat": "Gujarat", "gj": "Gujarat", "uttar pradesh": "Uttar Pradesh", "up": "Uttar Pradesh"}
key = df["Customer State"].str.strip().str.lower()
df["Customer State"] = key.map(fix)
print("not mapped:", df["Customer State"].isna().sum(), "|", df["Customer State"].value_counts().to_dict())
```

**Output**

```
not mapped: 0 | {'Maharashtra': 52, 'Uttar Pradesh': 24, 'Karnataka': 15, 'Gujarat': 15, 'Tamil Nadu': 14}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `.str.strip()` removes spaces at both ends; `.str.lower()` makes case irrelevant. 19 spellings shrink to 12 keys.
- **Lines 1 to 3** The dictionary maps each key, including abbreviations and typos, to one official name.
- **Line 6** Any spelling missing from the dictionary would become blank, so "not mapped: 0" proves the mapping is complete.

### <font color='green'>Extending it: payment and return flags</font>

```python
print(sorted(df["Payment Mode"].unique()), sorted(df["Returned?"].unique()))
pay = {"cod": "COD", "cash on delivery": "COD", "prepaid": "Prepaid", "upi": "Prepaid"}
df["Payment Mode"] = df["Payment Mode"].str.lower().map(pay)
df["Returned?"] = df["Returned?"].str.lower().str[0] == "y"
print(df["Payment Mode"].value_counts().to_dict(), "| returns:", df["Returned?"].sum())
```

**Output**

```
['COD', 'Cash on Delivery', 'Prepaid', 'UPI', 'cod', 'prepaid'] ['N', 'No', 'Y', 'Yes', 'no', 'yes']
{'COD': 86, 'Prepaid': 34} | returns: 32
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** UPI is paid before shipping, so it counts as Prepaid. That is a business rule; confirm it with the team.
- **Line 4** `.str[0]` takes the first letter. Comparing it with "y" turns six spellings into True or False, a proper Boolean column.
- COD is 86 orders, not 26. There are 32 returns, not 12.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
t = pd.Series([" Pune", "PUNE", "pune "])
print(t.nunique(), t.str.strip().str.lower().nunique())
```

**Options:**
- A) 1 1
- B) 3 1
- C) 3 3
- D) 3 2

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: before cleaning, spaces and case make all three different.
- **B)** Correct: three spellings before, one after stripping and lowering.
- **C)** Wrong: after cleaning, all three are "pune".
- **D)** Wrong: `.strip()` removes the spaces at both ends, so no difference is left.

---

## <font color='blue'>Topic 3: Give Columns Short, Clear Names in a Sensible Order</font> `22 min`

> <font color='purple'>**How do we stop typing `df[" Order Date"]`?**</font>

### <font color='green'>Example: rename and reorder</font>

**Predict before running: What will happen?**

```python
df = df.rename(columns=lambda c: c.strip())
df = df.rename(columns={"Order ID": "order_id", "Order Date": "order_date", "Customer State": "state",
                        "Amount (Rs)": "amount_rs", "Qty": "qty", "Payment Mode": "payment", "Returned?": "returned"})
df = df[["order_id", "order_date", "state", "payment", "qty", "amount_rs", "returned"]]
print(df.head(3))
print(df.dtypes.astype(str).to_dict())
```

**Output**

```
   order_id order_date          state  payment  qty  amount_rs  returned
0  MS-90100 2026-10-31     Tamil Nadu      COD    1        799     False
1  MS-90101 2026-11-21    Maharashtra      COD    1        599     False
2  MS-90102 2026-10-30  Uttar Pradesh  Prepaid    2       2198     False
{'order_id': 'str', 'order_date': 'datetime64[us]', 'state': 'str', 'payment': 'str', 'qty': 'int64', 'amount_rs': 'int64', 'returned': 'bool'}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.rename()` with a function applies it to every column name: here it strips stray spaces.
- **Lines 2 and 3** A dictionary renames each column to a short, lower-case name with underscores: no spaces, brackets or "?".
- **Line 4** Selecting a list of columns sets their order: identifier and date first, then who and how, then amounts, then the outcome.
- **Line 6** Every column now has the right type: dates, whole numbers and a True/False flag.

| Before | After | Why |
|:--|:--|:--|
| `' Order Date'` | `order_date` | no hidden space; easy to type |
| `'Amount (Rs)'` | `amount_rs` | no brackets; unit kept in the name |
| `'Returned?'` | `returned` | no punctuation; it is a True/False column |

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
u = pd.DataFrame({" A ": [1], "B": [2]})
u = u.rename(columns=lambda c: c.strip().lower())
print(u.columns.tolist())
```

**Options:**
- A) [' A ', 'B']
- B) ['A', 'B']
- C) [' a ', 'b']
- D) ['a', 'b']

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: `.rename()` applies the function to every name.
- **B)** Wrong: `.lower()` also changes the case.
- **C)** Wrong: `.strip()` removes the spaces.
- **D)** Correct: each name is stripped, then lowered.

---

## <font color='blue'>Topic 4: Answer the Returns Question on the Cleaned File</font> `26 min`

> <font color='purple'>**How wrong was the quick count on the raw file?**</font>

### <font color='green'>Example: raw vs cleaned counts</font>

**Predict before running: What will happen?**

```python
print("returns   raw 'Yes':", (raw["Returned?"] == "Yes").sum(), "| cleaned:", df["returned"].sum())
print("COD       raw 'COD':", (raw["Payment Mode"] == "COD").sum(), "| cleaned:", (df["payment"] == "COD").sum())
print("MH orders raw      :", (raw["Customer State"] == "Maharashtra").sum(), "| cleaned:", (df["state"] == "Maharashtra").sum())
```

**Output**

```
returns   raw 'Yes': 12 | cleaned: 32
COD       raw 'COD': 26 | cleaned: 86
MH orders raw      : 38 | cleaned: 52
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** An exact-text match on the raw file finds only one spelling. Each raw count misses most of the real orders.

### <font color='green'>Extending it: the answer, and a saved clean file</font>

```python
for p in ["COD", "Prepaid"]:
    d = df[df["payment"] == p]
    print(f"{p:<8} orders {len(d):>3}  returned {d['returned'].sum():>2}  rate {d['returned'].mean():.0%}")
mh = df[df["state"] == "Maharashtra"]
print("Maharashtra revenue Rs", mh["amount_rs"].sum(), "from", len(mh), "orders")
df.to_csv("shopmitra_orders_clean.csv", index=False)
```

**Output**

```
COD      orders  86  returned 30  rate 35%
Prepaid  orders  34  returned  2  rate 6%
Maharashtra revenue Rs 79253 from 52 orders
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** The mean of a True/False column is the share of True values: the return rate.
- **Line 5** Revenue works now because `amount_rs` is a number.
- **Line 6** `.to_csv(index=False)` saves the cleaned table, so the next analysis starts from clean data and doesn't repeat these steps.
- COD orders come back at 35%, nearly six times the prepaid rate of 6%. Most orders are COD, so this is a large cost.

<p align="center"><img src="images/tidy_01_before_after.png" alt="Left: exact-text counts on raw data vs cleaned counts: returns 12 vs 32, COD orders 26 vs 86, Maharashtra orders 38 vs 52. Right: return rate after cleaning, COD 35 percent vs prepaid 6 percent" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
v = pd.Series(["Y", "yes", "No", "n", "YES"])
print((v.str.lower().str[0] == "y").sum())
```

**Options:**
- A) 3
- B) 1
- C) 2
- D) 5

**Correct Answer:** A

**Explanation:**
- **A)** Correct: "Y", "yes" and "YES" all start with "y" after lowering.
- **B)** Wrong: that is an exact match on "yes" only.
- **C)** Wrong: "YES" also becomes "yes" after `.lower()`.
- **D)** Wrong: "No" and "n" start with "n".

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What does the operations head hear now?**</font>

### <font color='green'>Outcome</font>

| Problem | Fix | Result |
|:--|:--|:--|
| Amounts as "Rs. 799", "₹1,347" | remove non-digits, `.astype(int)` | total ₹1,67,980 |
| Quantities as "2 pcs" | remove " pcs", `.astype(int)` | 220 items |
| Dates as text, day first | `pd.to_datetime(format="%d-%m-%Y")` | 1 Oct to 30 Nov 2026 |
| 19 spellings of 5 states | strip, lower, map | Maharashtra 52 orders, not 38 |
| 6 payment and 6 return spellings | lower, map, first letter | 86 COD orders, 32 returns |
| Messy column names | strip, rename, reorder | `order_id` ... `returned` |

> <font color='green'>**Therefore,**</font> the first answer ("COD is rare and returns are few") came from counting one spelling of each value. After converting types and standardising text, COD is 86 of 120 orders and is returned 35% of the time, against 6% for prepaid. The team now has a clean file to test a fix, such as a small discount for paying online.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Converting types | Remove what isn't part of the number, then `.astype()`; use `pd.to_datetime()` with an explicit `format=`; check the result with a sum or the min and max. |
| Fixing text | `.str.strip()` and `.str.lower()` first, then `.map()` with a dictionary; count unmapped values to prove the mapping is complete. |
| Renaming and reorganising | Strip names, rename to short lower-case names, and select columns in a logical order. |
| Preparing a messy dataset | Clean every column the question needs, compare with raw counts, and save the clean file. |
| **Practical value** | The team saw that COD returns are a major cost, which raw counts had hidden. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
