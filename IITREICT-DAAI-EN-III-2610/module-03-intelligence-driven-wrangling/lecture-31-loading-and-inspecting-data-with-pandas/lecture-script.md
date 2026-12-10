# <font color='#1d4ed8'>Lecture Script: Loading and Inspecting Data with Pandas</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Load the restaurant file and look at its first and last rows | Load tabular data from a CSV into a DataFrame | 22 |
| 2 | Get the table's size, types and summary numbers | Inspect data with head, info, shape, and describe | 30 |
| 3 | Find the columns that are not what they seem | Read column types and spot obvious issues | 32 |
| 4 | Write the issue list and take a careful first look | Take a first look at a real dataset such as Zomato restaurant data | 24 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Outputs are from pandas 3.0. On pandas 2.x (Colab may have either), text columns show `object` instead of `str` in `info()`, the first line of `info()` reads `<class 'pandas.core.frame.DataFrame'>`, and the error message in Topic 3 is worded differently. The counts and numbers are the same. This session finds problems; fixing them is the subject of the cleaning sessions.

---

## <font color='blue'>Scenario</font>

FoodScout is a Zomato-style restaurant discovery app. Its market-research team has exported 120 Bengaluru restaurant listings to write a short report: average rating and average cost for two, by area.

| name | area | cuisine | rating | votes | cost_for_two | online_order | book_table |
|:--|:--|:--|:-:|:-:|:-:|:-:|:-:|
| Brew Corner | Jayanagar | South Indian | 4.0 | 1687 | 700 | No | No |

> <font color="red">**🎯 Instructor Note**</font> Zomato is only the setting. Don't say it uses this process or data. The 120 listings in `data/foodscout_restaurants.csv` are invented for teaching, in the shape of a typical restaurant export.

---

## <font color='blue'>Problem Statement</font>

Last quarter's report said the average cost for two in Koramangala was over ₹1,800. Restaurant owners questioned it, and the team found that one listing had a typing error. The numbers had gone into the report without anyone looking at the data first.

> <font color='purple'>**What should we check in a new dataset before calculating anything from it?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "You open a 120-row file of restaurants. How many problems do you expect to find before any analysis?" Options: "None, it is an export", "1 or 2", "3 to 5", "More than 5". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already know DataFrames, Series, `.shape`, `.dtypes` and `.astype()`. Each new tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `pd.read_csv()`, `.head()`, `.tail()`, `.columns` | open the file and look at it |
| 2 | `.info()`, `.describe()`, `.value_counts()` | size, types, blanks and spread |
| 3 | `pd.to_numeric(errors="coerce")`, `.unique()`, `.isna()`, `.duplicated()` | find what is wrong |
| 4 | a dictionary of issue counts | a list to fix before analysis |

---

## <font color='blue'>How: From File to Issue List</font>

```mermaid
flowchart LR
    A["Topic 1<br>Load and look"] --> B["Topic 2<br>Size and types"]
    B --> C["Topic 3<br>Spot issues"]
    C --> D["Topic 4<br>Issue list"]
    D --> E["Closing<br>Safe first look"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Load the Restaurant File and Look at Its First and Last Rows</font> `22 min`

> <font color='purple'>**How do we get a csv file into a DataFrame in one line?**</font>

### <font color='green'>Example: `read_csv()` and `head()`</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Last session we read csv files with the csv module and then built a DataFrame. Ask: "What will `read_csv()` do with numbers?"

```python
import pandas as pd
pd.set_option("display.width", 120); pd.set_option("display.max_columns", 10)
df = pd.read_csv("foodscout_restaurants.csv")
print(type(df).__name__, df.shape)
print(df.head(3))
```

**Output**

```
DataFrame (120, 8)
          name        area       cuisine rating  votes cost_for_two online_order book_table
0  Brew Corner   Jayanagar  South Indian    4.0   1687          700           No         No
1  Brew Corner  HSR Layout  North Indian    3.7     37        1,000           No         No
2   Green Cafe  Whitefield      Desserts    4.0   1951          800           No         No
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Display settings, so all 8 columns fit on screen without "..." in the middle.
- **Line 3** `pd.read_csv()` reads the file straight into a DataFrame and guesses each column's type.
- **Line 5** `.head(3)` shows the first 3 rows; with no number, it shows 5.
- Two different restaurants share the name "Brew Corner", in different areas. A name alone does not identify a restaurant.

### <font color='green'>Extending it: the end of the file</font>

```python
print(df.tail(2))
print(df.columns.tolist())
```

**Output**

```
              name         area  cuisine rating  votes cost_for_two online_order book_table
118  Biryani Table  Koramangala  Biryani    4.2   1315          400          Yes        Yes
119    Udupi House  Koramangala  Biryani    4.3   1713          300           No         No
['name', 'area', 'cuisine', 'rating', 'votes', 'cost_for_two', 'online_order', 'book_table']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.tail(2)` shows the last 2 rows. Exports sometimes end with totals or blank rows, so check the end too.
- **Line 2** `.columns.tolist()` lists the column names exactly as spelled, which we need for every later step.

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
print(pd.DataFrame({"a": range(50), "b": range(50)}).head().shape)
```

**Options:**
- A) (50, 2)
- B) (2, 5)
- C) (5, 2)
- D) (5,)

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: that is the full table; `.head()` keeps only the first rows.
- **B)** Wrong: shape lists rows first, then columns.
- **C)** Correct: `.head()` with no number gives 5 rows, and there are 2 columns.
- **D)** Wrong: a DataFrame's shape has two numbers.

---

## <font color='blue'>Topic 2: Get the Table's Size, Types and Summary Numbers</font> `30 min`

> <font color='purple'>**What does the whole table look like, without reading 120 rows?**</font>

### <font color='green'>Example: `info()`</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask: "Which columns should be numbers?" Learners should name rating, votes and cost_for_two.

```python
df.info()
```

**Output**

```
<class 'pandas.DataFrame'>
RangeIndex: 120 entries, 0 to 119
Data columns (total 8 columns):
 #   Column        Non-Null Count  Dtype
---  ------        --------------  -----
 0   name          120 non-null    str  
 1   area          120 non-null    str  
 2   cuisine       115 non-null    str  
 3   rating        120 non-null    str  
 4   votes         120 non-null    int64
 5   cost_for_two  120 non-null    str  
 6   online_order  120 non-null    str  
 7   book_table    120 non-null    str  
dtypes: int64(1), str(7)
memory usage: 7.6 KB
```

#### <font color='#c2410c'>Code Explanation</font>

- `.info()` prints the row count, every column, its **non-null count** (cells that are not blank) and its type.
- **cuisine** has 115 non-null of 120: 5 blanks.
- **rating** and **cost_for_two** are text (`str`), though they should be numbers. Only **votes** was read as a number.

### <font color='green'>Extending it: `describe()` and `value_counts()`</font>

> <font color='purple'>**What are the typical values?**</font>

```python
print(df.describe().round(1))
print(df["area"].value_counts())
```

**Output**

```
        votes
count   120.0
mean   1290.1
std     676.8
min       0.0
25%     850.5
50%    1415.0
75%    1860.0
max    2345.0
area
Jayanagar      29
HSR Layout     28
Koramangala    27
Whitefield     22
Indiranagar    14
Name: count, dtype: int64
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.describe()` summarises the number columns: count, mean, spread, minimum, quartiles and maximum. Only `votes` appears, which confirms that rating and cost are not numbers yet.
- A minimum of 0 votes means at least one listing has no reviews.
- **Line 2** `.value_counts()` counts each value in a text column. Indiranagar has 14 listings, so its averages will rest on fewer restaurants.

| Method | Tells you |
|:--|:--|
| `.shape` | rows and columns |
| `.head()`, `.tail()` | what real rows look like |
| `.info()` | types and blank counts per column |
| `.describe()` | spread of the number columns |
| `.value_counts()` | how often each value appears |

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
t = pd.DataFrame({"x": [1, 2, None], "y": ["p", None, None]})
print(t["x"].count(), t["y"].count(), t.shape[0])
```

**Options:**
- A) 3 3 3
- B) 2 1 2
- C) 2 1 3
- D) 3 1 3

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: `.count()` skips blanks, so it is not always the row count.
- **B)** Wrong: `.shape[0]` counts all rows, blanks included, so it is 3.
- **C)** Correct: x has 2 values, y has 1, and there are 3 rows. This is the same "non-null count" that `.info()` shows.
- **D)** Wrong: x has one blank, so its count is 2.

---

## <font color='blue'>Topic 3: Find the Columns That Are Not What They Seem</font> `32 min`

> <font color='purple'>**Why are rating and cost text, and what else is hiding?**</font>

### <font color='green'>Example: the rating column</font>

**Predict before running: What will happen?**

```python
print(df["rating"].dtype, df["rating"].head(4).tolist())
try:
    df["rating"].mean()
except TypeError as e:
    print("TypeError:", str(e)[:60])
odd = pd.to_numeric(df["rating"], errors="coerce").isna()
print(df["rating"][odd].value_counts().to_dict())
```

**Output**

```
str ['4.0', '3.7', '4.0', '3.8']
TypeError: Cannot perform reduction 'mean' with string dtype
{'NEW': 7, '-': 2}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** The first ratings look like numbers, but they are stored as text.
- **Line 3** The average fails, because text can't be averaged.
- **Line 6** `pd.to_numeric(errors="coerce")` converts what it can and turns the rest into blanks; `.isna()` marks those blanks. This finds the values that are not numbers.
- 7 restaurants are "NEW" (too few reviews to rate) and 2 show "-". These 9 entries made pandas read the whole column as text.

### <font color='green'>Extending it: the cost column</font>

```python
print(df["cost_for_two"].unique().tolist())
cost = pd.to_numeric(df["cost_for_two"].str.replace(",", ""))
print(cost.max(), "|", df["name"][cost.idxmax()], df["area"][cost.idxmax()])
```

**Output**

```
['700', '1,000', '800', '600', '500', '2,000', '400', '25,000', '1,200', '300', '1,500']
25000 | Coastal Point Koramangala
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.unique()` lists each different value once. The commas in "1,000" made pandas read the column as text.
- **Line 2** Remove the commas, then convert. This is a temporary copy for checking; `df` is unchanged.
- **Line 3** `.idxmax()` gives the row label of the largest value. ₹25,000 for two in Koramangala is almost certainly ₹2,500 typed with an extra zero: last quarter's error.

### <font color='green'>Extending it: blanks and duplicates</font>

```python
print(df.isna().sum()[df.isna().sum() > 0].to_dict())
print(df.duplicated().sum(), "exact duplicate rows")
print(df[df.duplicated(keep=False)].sort_values("name")[["name", "area", "rating", "votes"]])
```

**Output**

```
{'cuisine': 5}
3 exact duplicate rows
               name        area rating  votes
79    Brew Junction   Jayanagar    3.2    321
91    Brew Junction   Jayanagar    3.2    321
27   Coastal Corner   Jayanagar    4.5   1091
76   Coastal Corner   Jayanagar    4.5   1091
72   Royal Junction  HSR Layout    3.9    661
113  Royal Junction  HSR Layout    3.9    661
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.isna().sum()` counts blanks per column; only cuisine has any.
- **Line 2** `.duplicated()` marks a row that exactly repeats an earlier row: 3 restaurants were exported twice.
- **Line 3** `keep=False` marks both copies so we can see them side by side. Selecting rows with a True/False condition and `.sort_values()` are covered in the next sessions.

> <font color="red">**🎯 Instructor Note**</font> Point out that duplicates would count these 3 restaurants twice in every average.

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
s = pd.Series(["4.1", "NEW", "3.8", "-"])
print(pd.to_numeric(s, errors="coerce").isna().sum())
```

**Options:**
- A) 0
- B) 4
- C) 1
- D) 2

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: "NEW" and "-" can't become numbers, so they become blanks.
- **B)** Wrong: "4.1" and "3.8" convert to numbers.
- **C)** Wrong: both "NEW" and "-" fail to convert.
- **D)** Correct: 2 values can't be converted, so 2 blanks are counted.

---

## <font color='blue'>Topic 4: Write the Issue List and Take a Careful First Look</font> `24 min`

> <font color='purple'>**What do we hand over before anyone calculates averages?**</font>

### <font color='green'>Example: the issue list</font>

**Predict before running: What will happen?**

```python
issues = {"rating not a number (NEW or -)": int(odd.sum()),
          "cost_for_two stored as text with commas": int(df["cost_for_two"].str.contains(",").sum()),
          "cost_for_two above Rs 5,000": int((cost > 5000).sum()),
          "cuisine missing": int(df["cuisine"].isna().sum()),
          "exact duplicate rows": int(df.duplicated().sum())}
for k, v in issues.items(): print(f"{v:>3}  {k}")
```

**Output**

```
  9  rating not a number (NEW or -)
 53  cost_for_two stored as text with commas
  1  cost_for_two above Rs 5,000
  5  cuisine missing
  3  exact duplicate rows
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 5** Each count comes from a check we ran; nothing is typed by hand.
- **Line 2** `.str.contains(",")` marks text values with a comma: 53 costs of ₹1,000 or more.
- **Line 6** `:>3` right-aligns each count in 3 spaces so the list lines up.

<p align="center"><img src="images/inspect_01_issues.png" alt="Bar chart of five data issues: cost_for_two has commas 53 rows, rating not a number 9 rows, cuisine missing 5 rows, exact duplicate rows 3, cost above Rs 5,000 1 row, each labelled with the method that found it" width="900"></p>

### <font color='green'>Extending it: a careful first look</font>

> <font color='purple'>**What changes if the typo is left in?**</font>

```python
r = pd.to_numeric(df["rating"], errors="coerce")
print("rated restaurants:", r.notna().sum(), "| mean rating:", round(r.mean(), 2))
print("mean cost for two, as read:", round(cost.mean()), "| without the 25,000 row:", round(cost[cost <= 5000].mean()))
```

**Output**

```
rated restaurants: 111 | mean rating: 3.86
mean cost for two, as read: 1078 | without the 25,000 row: 876
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** The mean rating covers 111 restaurants with a real rating; the 9 unrated ones are left out, not counted as 0.
- **Line 3** One typo raises the average cost for two across the whole city by ₹202. Within Koramangala alone, it raises the average from ₹988 to ₹1,878, the figure in last quarter's report.
- These are first-look numbers only. The duplicates are still in, and the report needs the cleaning steps first.

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
c = pd.Series(["800", "1,200", "500"])
print(pd.to_numeric(c.str.replace(",", "")).sum())
```

**Options:**
- A) 2500
- B) "8001,200500"
- C) 1301
- D) An error, because of the comma

**Correct Answer:** A

**Explanation:**
- **A)** Correct: removing the comma gives 800, 1200 and 500, which add up to 2500.
- **B)** Wrong: the values are converted to numbers before summing, so they are added, not joined.
- **C)** Wrong: "1,200" becomes 1200 after the comma is removed, not 1.
- **D)** Wrong: `.str.replace(",", "")` removes the comma first.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What does the research team know now that it didn't before?**</font>

### <font color='green'>Outcome</font>

| Check | Found |
|:--|:--|
| Shape | 120 rows, 8 columns |
| Types | rating and cost_for_two read as text; only votes is a number |
| Ratings | 7 "NEW" and 2 "-" |
| Costs | 53 with commas; 1 typo at ₹25,000 (Coastal Point, Koramangala) |
| Blanks | 5 missing cuisines |
| Duplicates | 3 restaurants exported twice |
| Effect of the typo | average cost for two ₹1,078 instead of ₹876 |

> <font color='green'>**Therefore,**</font> last quarter's report was wrong because numbers were calculated before anyone looked at the data. Ten minutes of inspection (`head`, `info`, `describe`, then targeted checks) found five problems in 120 rows, including the ₹25,000 typo that inflated the city's average cost for two by ₹202. The team now has an issue list to fix before the report.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "3 to 5" was the closest guess. This file had five separate problems.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Loading a CSV | `pd.read_csv()` reads a file into a DataFrame in one line and guesses each column's type. |
| head, info, shape, describe | Look at both ends, then the types and blank counts, then the spread of the numbers. |
| Column types and obvious issues | A number column read as text means something in it is not a number: find it with `to_numeric(errors="coerce")`. |
| A first look at a real dataset | Write an issue list with counts, and treat any average as provisional until the issues are fixed. |
| **Practical value** | The team found the typo behind last quarter's wrong report before writing this quarter's. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
