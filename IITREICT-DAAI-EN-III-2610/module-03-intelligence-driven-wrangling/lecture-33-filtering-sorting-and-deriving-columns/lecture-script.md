# <font color='#1d4ed8'>Lecture Script: Filtering, Sorting, and Deriving Columns</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Keep only the rides that match one or more conditions | Filter rows with one or more conditions | 24 |
| 2 | Put rides in order by one or more columns | Sort a DataFrame by one or more columns | 24 |
| 3 | Work out fare per km, speed and trip type for every ride | Create derived columns from existing ones | 30 |
| 4 | Find which rides pay drivers least, and why | Answer a business question by combining these operations | 30 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Learners know `read_csv()`, `.loc[]`, boolean masks with `&`, and NumPy arrays. Grouping (`groupby`) comes in a later session, so Topic 4 compares cities with a short loop.

---

## <font color='blue'>Scenario</font>

CityRide is an Ola-style ride-hailing app running in four cities. Its driver-operations team has an export of 120 completed rides.

| ride_id | city | driver_id | km | minutes | fare_rs | surge | rider_rating |
|:--|:--|:--|:-:|:-:|:-:|:-:|:-:|
| CR6001 | Chennai | D12 | 12.1 | 54 | 251 | No | 4.0 |

> <font color="red">**🎯 Instructor Note**</font> Ola is only the setting. Don't say it uses this process or data. The 120 rides in `data/cityride_rides.csv` are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

Drivers in Pune have started refusing long trips. They say airport and highway rides "aren't worth the fuel". The operations lead looked at the most expensive rides and saw nothing odd, and thinks drivers are just tired of traffic.

> <font color='purple'>**Do some rides really pay drivers less, and if so, which ones?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "To find the rides that pay drivers worst, which column would you sort by?" Options: "fare_rs", "km", "a new column: fare per km", "rider_rating". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already know DataFrames, `.loc[]`, boolean masks and NumPy. Each new tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `df[mask]`, `&`, `\|`, `.isin()` | keep the rows you want |
| 2 | `.sort_values()`, `ascending=` | put rows in order |
| 3 | arithmetic on columns, `np.where()` | add new columns |
| 4 | filter, then derive, then sort | answer a question |

---

## <font color='blue'>How: From 120 Rides to One Finding</font>

```mermaid
flowchart LR
    A["Topic 1<br>Filter"] --> B["Topic 2<br>Sort"]
    B --> C["Topic 3<br>Derive"]
    C --> D["Topic 4<br>Combine"]
    D --> E["Closing<br>Pune's long trips"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Keep Only the Rides That Match One or More Conditions</font> `24 min`

> <font color='purple'>**How do we look at only the rides that matter for a question?**</font>

### <font color='green'>Example: load the rides</font>

```python
import pandas as pd
import numpy as np
pd.set_option("display.width", 120); pd.set_option("display.max_columns", 10)
df = pd.read_csv("cityride_rides.csv")
print(df.shape)
print(df.head(3))
```

**Output**

```
(120, 8)
  ride_id       city driver_id    km  minutes  fare_rs surge  rider_rating
0  CR6001    Chennai       D12  12.1       54      251    No           4.0
1  CR6002  Hyderabad       D04   7.4       36      242   Yes           4.8
2  CR6003       Pune       D31  16.0       71      271   Yes           4.9
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** NumPy is needed in Topic 3.
- **Line 6** Each row is one completed ride. `surge` says whether surge pricing was on.

### <font color='green'>Extending it: one condition</font>

**Predict before running: What will happen?**

```python
pune = df[df["city"] == "Pune"]
print(len(pune), "Pune rides |", (df["km"] > 10).sum(), "rides over 10 km")
```

**Output**

```
33 Pune rides | 68 rides over 10 km
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `df[mask]` is a short form of `df.loc[mask]`: it keeps the rows where the mask is True.
- **Line 2** Summing a mask counts the True rows without building a new table.

### <font color='green'>Extending it: several conditions</font>

> <font color='purple'>**How do we say "and", "or" and "one of these"?**</font>

```python
long_plain = df[(df["km"] > 10) & (df["surge"] == "No")]
south = df[df["city"].isin(["Chennai", "Hyderabad"])]
odd = df[(df["km"] < 3) | (df["fare_rs"] > 600)]
print(len(long_plain), len(south), len(odd))
```

**Output**

```
51 58 9
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `&` means **and**: long rides without surge. Each condition needs its own brackets.
- **Line 2** `.isin([...])` means "equal to any of these", shorter than several `|` conditions.
- **Line 3** `|` means **or**: very short rides or very expensive ones, a quick way to pull unusual rides for checking.

| Symbol | Meaning | Keeps a row when |
|:-:|:--|:--|
| `&` | and | every condition is True |
| `\|` | or | at least one condition is True |
| `~` | not | the condition is False |

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
t = pd.DataFrame({"km": [4, 12, 15, 8], "surge": ["No", "Yes", "No", "No"]})
print(len(t[(t["km"] > 10) | (t["surge"] == "Yes")]))
```

**Options:**
- A) 1
- B) 2
- C) 3
- D) 4

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: that would be `&`, where only the 12 km surge ride meets both conditions.
- **B)** Correct: the 12 km and 15 km rides are over 10 km; the only surge ride is also the 12 km one, so it is counted once.
- **C)** Wrong: the 4 km and 8 km rides meet neither condition.
- **D)** Wrong: `|` still drops rows that fail both conditions.

---

## <font color='blue'>Topic 2: Put Rides in Order by One or More Columns</font> `24 min`

> <font color='purple'>**What did the operations lead see when she sorted by fare?**</font>

### <font color='green'>Example: sort by one column</font>

**Predict before running: What will happen?**

```python
print(df.sort_values("fare_rs", ascending=False).head(3)[["ride_id", "city", "km", "fare_rs", "surge"]])
```

**Output**

```
   ride_id       city    km  fare_rs surge
34  CR6035    Chennai  26.0      693   Yes
78  CR6079  Hyderabad  26.6      666   Yes
93  CR6094    Chennai  19.7      544   Yes
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.sort_values(column)` sorts smallest first; `ascending=False` puts the largest first. It returns a new table; `df` itself is unchanged.
- The top fares are long surge rides. Sorting by the raw fare tells us which rides cost most, not which pay drivers fairly, so it hid the Pune problem.

### <font color='green'>Extending it: sort by two columns</font>

```python
s = df.sort_values(["city", "km"], ascending=[True, False])
print(s[["ride_id", "city", "km", "fare_rs"]].head(4))
```

**Output**

```
   ride_id       city    km  fare_rs
63  CR6064  Bengaluru  25.5      475
31  CR6032  Bengaluru  24.9      469
80  CR6081  Bengaluru  23.3      415
12  CR6013  Bengaluru  23.2      441
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** A list of columns sorts by the first, then breaks ties with the second. `ascending` takes one True/False per column: city A to Z, then km largest first.
- The row labels on the left (63, 31 ...) travel with their rows, so you can still find each ride in `df`.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
u = pd.DataFrame({"c": ["B", "A", "B", "A"], "v": [1, 5, 9, 2]})
print(u.sort_values(["c", "v"], ascending=[True, False])["v"].tolist())
```

**Options:**
- A) [2, 5, 1, 9]
- B) [9, 5, 2, 1]
- C) [5, 2, 9, 1]
- D) [1, 9, 5, 2]

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: v is sorted largest first inside each group, so 5 comes before 2.
- **B)** Wrong: that sorts by v alone and ignores c.
- **C)** Correct: the A rows come first (5, then 2), then the B rows (9, then 1).
- **D)** Wrong: the B rows come after the A rows, because c is sorted A to Z.

---

## <font color='blue'>Topic 3: Work Out Fare per Km, Speed and Trip Type for Every Ride</font> `30 min`

> <font color='purple'>**What number would compare a 5 km ride fairly with a 25 km ride?**</font>

A **derived column** is a new column calculated from existing ones. pandas works on whole columns at once, as NumPy does with arrays.

### <font color='green'>Example: three derived columns</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask: "Will a short ride or a long ride have the higher fare per km?" The fixed base fare makes short rides higher.

```python
df["fare_per_km"] = (df["fare_rs"] / df["km"]).round(1)
df["kmph"] = (df["km"] / df["minutes"] * 60).round(1)
df["trip_type"] = np.where(df["km"] > 10, "long", "short")
print(df[["ride_id", "km", "minutes", "fare_rs", "fare_per_km", "kmph", "trip_type"]].head(4))
```

**Output**

```
  ride_id    km  minutes  fare_rs  fare_per_km  kmph trip_type
0  CR6001  12.1       54      251         20.7  13.4      long
1  CR6002   7.4       36      242         32.7  12.3     short
2  CR6003  16.0       71      271         16.9  13.5      long
3  CR6004   6.9       26      170         24.6  15.9     short
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Dividing one column by another works row by row. Assigning to a new name adds the column to `df`.
- **Line 2** Average speed in km per hour, a check on traffic.
- **Line 3** `np.where(condition, a, b)` gives `a` where the condition is True and `b` elsewhere: a label for each ride.
- Ride CR6003 is a long Pune ride at ₹16.9 per km even with surge on, lower than the Chennai ride above it without surge.

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
w = pd.DataFrame({"fare": [200, 330], "km": [8, 11]})
w["per_km"] = w["fare"] / w["km"]
print(w["per_km"].tolist())
```

**Options:**
- A) [0.04, 0.03]
- B) [208, 341]
- C) [26.5, 26.5]
- D) [25.0, 30.0]

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: that divides km by fare.
- **B)** Wrong: that adds the columns.
- **C)** Wrong: that is the total fare divided by total km, not row by row.
- **D)** Correct: 200 / 8 = 25.0 and 330 / 11 = 30.0, one value per row.

---

## <font color='blue'>Topic 4: Find Which Rides Pay Drivers Least, and Why</font> `30 min`

> <font color='purple'>**Which rides earn the least per km once surge is set aside?**</font>

The question needs all three operations: **filter** out surge rides, **sort** by the **derived** fare per km, and look at the bottom.

### <font color='green'>Example: the lowest-paying rides</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask: "Will the 15 lowest-paying rides be spread across all four cities?"

```python
plain = df[df["surge"] == "No"]
low = plain.sort_values("fare_per_km").head(15)
print(low[["ride_id", "city", "km", "fare_rs", "fare_per_km"]].head(6))
print(low["city"].value_counts().to_dict(), "| all long:", (low["trip_type"] == "long").all())
```

**Output**

```
    ride_id  city    km  fare_rs  fare_per_km
47   CR6048  Pune  26.3      262         10.0
40   CR6041  Pune  27.0      275         10.2
76   CR6077  Pune  23.8      244         10.3
119  CR6120  Pune  23.1      239         10.3
102  CR6103  Pune  20.7      223         10.8
33   CR6034  Pune  26.1      285         10.9
{'Pune': 15} | all long: True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Filter first, so surge pricing doesn't blur the comparison.
- **Line 2** Sort by the derived column, smallest first, and keep the bottom 15.
- **Line 4** `.all()` is True only if every value is True. All 15 lowest-paying rides are long trips in Pune.

### <font color='green'>Extending it: is it Pune, or long trips everywhere?</font>

```python
for c in ["Bengaluru", "Chennai", "Hyderabad", "Pune"]:
    for tt in ["short", "long"]:
        r = plain[(plain["city"] == c) & (plain["trip_type"] == tt)]
        print(f"{c:<10} {tt:<5} rides {len(r):>2}  Rs/km {r['fare_per_km'].mean():.1f}")
```

**Output**

```
Bengaluru  short rides 13  Rs/km 28.1
Bengaluru  long  rides 10  Rs/km 20.0
Chennai    short rides  7  Rs/km 30.2
Chennai    long  rides 14  Rs/km 19.1
Hyderabad  short rides 13  Rs/km 28.9
Hyderabad  long  rides 10  Rs/km 18.8
Pune       short rides 11  Rs/km 26.5
Pune       long  rides 17  Rs/km 11.8
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Two conditions pick one city and one trip type at a time.
- Long trips pay less per km everywhere, because the base fare is spread over more km. But Pune's long trips pay ₹11.8 per km against ₹18.8 to ₹20.0 elsewhere, while Pune's short trips are normal.
- That points to Pune's long-distance rate, not to drivers or traffic. The team should check the rate card used for Pune rides over 10 km.

<p align="center"><img src="images/derive_01_fare_per_km.png" alt="Grouped bar chart of average fare per km for non-surge rides by city: short trips 26.5 to 30.2 everywhere; long trips 18.8 to 20.0 in Bengaluru, Chennai and Hyderabad but 11.8 in Pune, highlighted in red" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
v = pd.DataFrame({"city": ["P", "Q", "P"], "fare": [300, 250, 120], "km": [20, 10, 6]})
v["pk"] = v["fare"] / v["km"]
print(v[v["city"] == "P"].sort_values("pk")["fare"].tolist())
```

**Options:**
- A) [300, 120]
- B) [120, 300]
- C) [250, 300, 120]
- D) [300, 250, 120]

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the P rides pay 15 and 20 per km, so the ₹300 ride comes first.
- **B)** Wrong: that sorts by fare, not by fare per km.
- **C)** Wrong: the filter removes the Q ride.
- **D)** Wrong: the Q ride is filtered out before sorting.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What does the operations lead take to the pricing team?**</font>

### <font color='green'>Outcome</font>

| Step | Operation | Result |
|:--|:--|:--|
| Sort by fare | sort only | top rides are long surge rides; nothing odd |
| Remove surge rides | filter | 51 long non-surge rides across four cities |
| Add fare per km | derive | a fair way to compare short and long rides |
| Sort by fare per km | combine | the 15 lowest-paying rides are all long Pune trips |
| Compare city and trip type | filter in a loop | Pune long trips ₹11.8 per km vs ₹18.8 to ₹20.0 elsewhere |

> <font color='green'>**Therefore,**</font> the Pune drivers were right. The lead missed it by sorting by the raw fare. Removing surge rides, adding fare per km and sorting by it showed that Pune's long trips pay about 40% less per km than long trips in the other three cities, while Pune's short trips are normal. The next step is to check the rate card for Pune rides over 10 km.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "a new column: fare per km". Sorting by fare or km alone hides the problem.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Filtering rows | `df[mask]` keeps True rows; combine with `&` (and), `\|` (or), `~` (not), each condition in brackets; `.isin()` for lists. |
| Sorting | `.sort_values(col)`, `ascending=False` for largest first; a list of columns sorts by the first, then breaks ties. |
| Derived columns | Column arithmetic works row by row; `np.where()` labels rows by a condition. |
| Answering a business question | Filter out what blurs the comparison, derive a fair measure, then sort by it. |
| **Practical value** | The operations team found an underpaid trip type instead of blaming drivers. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
