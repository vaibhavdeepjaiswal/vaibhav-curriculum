# <font color='#1d4ed8'>Lecture Script: Cleaning Data I: Missing Values and Duplicates</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Find every blank in the export and ask why it is blank | Detect missing values in a DataFrame | 24 |
| 2 | Decide, column by column, whether to drop, fill or leave each blank | Handle missing values by dropping or filling, and choose sensibly | 32 |
| 3 | Find bookings that were entered twice and remove the copies | Find and remove duplicate rows | 28 |
| 4 | Rebuild last month's report and compare | Explain why cleaning matters before analysis | 24 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Learners know `read_csv()`, `.info()`, `.isna()`, `.duplicated()`, boolean masks and `.loc[]`. They have seen `.isna()` and `.duplicated()` used to spot problems; this session decides what to do about them. Outputs are from pandas 3.0; on pandas 2.x the numbers are the same.

---

## <font color='blue'>Scenario</font>

CareSlot is a Practo-style doctor booking app. Its three partner clinics in Pune share one monthly report built from the booking export.

| booking_id | clinic | doctor | patient_id | slot | status | wait_min | fee_rs | rating |
|:--|:--|:--|:--|:--|:--|:-:|:-:|:-:|
| BK4010 | Baner | Dr. Sayed | P527 | 2026-11-08 10:30 | completed | 16 | 500 | (blank) |

> <font color="red">**🎯 Instructor Note**</font> Practo is only the setting. Don't say it uses this process or data. The 120 rows in `data/careslot_bookings.csv` are invented for teaching. The first line of the file after the header is completely blank, as exports sometimes are.

---

## <font color='blue'>Problem Statement</font>

Last month's report showed 118 bookings, revenue of ₹49,400 and an average patient rating of 2.4 out of 5. The doctors were alarmed by the rating, and the accounts team said the revenue looked too low. The analyst had loaded the export and calculated straight away, filling every blank with 0 so that the numbers "worked".

> <font color='purple'>**Which of last month's numbers were wrong, and what should be done with blanks and repeated rows?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "A patient skipped the rating question. What should the rating be?" Options: "0", "The average of the other ratings", "Leave it blank", "Delete the booking". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already know `.isna()`, `.duplicated()` and boolean masks. Each new tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `.isna().sum()`, `.isna().all(axis=1)` | where the blanks are |
| 2 | `.dropna()`, `.fillna()`, `.map()` | drop, fill or leave |
| 3 | `.duplicated(subset=...)`, `.drop_duplicates()` | find and remove copies |
| 4 | a small report function | before vs after |

---

## <font color='blue'>How: From a Raw Export to a Report You Can Trust</font>

```mermaid
flowchart LR
    A["Topic 1<br>Find blanks"] --> B["Topic 2<br>Drop, fill or leave"]
    B --> C["Topic 3<br>Remove copies"]
    C --> D["Topic 4<br>Rebuild report"]
    D --> E["Closing<br>Why it matters"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Find Every Blank in the Export and Ask Why It Is Blank</font> `24 min`

> <font color='purple'>**Where are the blanks?**</font>

### <font color='green'>Example: count blanks per column</font>

**Predict before running: What will happen?**

```python
import pandas as pd
pd.set_option("display.width", 120); pd.set_option("display.max_columns", 10)
raw = pd.read_csv("careslot_bookings.csv")
print(raw.shape)
print(raw.isna().sum().to_dict())
```

**Output**

```
(120, 9)
{'booking_id': 2, 'clinic': 2, 'doctor': 2, 'patient_id': 2, 'slot': 2, 'status': 2, 'wait_min': 14, 'fee_rs': 21, 'rating': 55}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** `.isna()` marks each blank cell True; `.sum()` counts them per column. pandas shows blanks as `NaN` ("not a number").
- Every column has at least 2 blanks, which suggests 2 rows that are blank everywhere. rating has 55 blanks: almost half the rows.

### <font color='green'>Extending it: rows that are blank everywhere</font>

```python
blank_rows = raw.isna().all(axis=1)
print("completely blank rows:", blank_rows.sum(), "at", raw.index[blank_rows].tolist())
print(raw.loc[1:2, ["booking_id", "doctor", "status", "wait_min", "fee_rs", "rating"]])
```

**Output**

```
completely blank rows: 2 at [0, 34]
  booking_id     doctor     status  wait_min  fee_rs  rating
1     BK4010  Dr. Sayed  completed      16.0   500.0     NaN
2     BK4029  Dr. Sayed  completed      31.0     NaN     4.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.all(axis=1)` checks across each **row**: True only if every cell in the row is blank. Rows 0 and 34 are empty lines from the export.
- **Line 3** Two ordinary bookings: one has no rating, the other has no fee. These are different kinds of blank.
- wait_min shows 16.0 rather than 16: a number column with blanks is stored as decimals.

### <font color='green'>Extending it: why is each blank there?</font>

> <font color='purple'>**Is a blank a mistake, or does it mean something?**</font>

```python
df = raw.dropna(how="all")
print("wait_min blank, by status:", df.loc[df["wait_min"].isna(), "status"].value_counts().to_dict())
print("fee_rs blank, by status  :", df.loc[df["fee_rs"].isna(), "status"].value_counts().to_dict())
print("rating blank, by status  :", df.loc[df["rating"].isna(), "status"].value_counts().to_dict())
```

**Output**

```
wait_min blank, by status: {'no-show': 12}
fee_rs blank, by status  : {'completed': 19}
rating blank, by status  : {'completed': 41, 'no-show': 12}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.dropna(how="all")` removes only rows where **every** value is blank: the 2 empty lines.
- **wait_min** is blank only for no-shows. A patient who never came had no wait: the blank is correct.
- **fee_rs** is blank only for completed visits. These patients were seen, so a fee was charged and the entry is missing.
- **rating** is blank for all 12 no-shows and for 41 patients who skipped the question.

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
t = pd.DataFrame({"a": [1, None, None], "b": [None, None, 5]})
print(t.isna().sum().sum(), t.isna().all(axis=1).sum(), len(t.dropna()))
```

**Options:**
- A) 4 2 1
- B) 4 1 0
- C) 2 1 0
- D) 4 1 2

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: only the middle row is blank in both columns.
- **B)** Correct: 4 blank cells, 1 completely blank row, and `.dropna()` with no options removes any row with a blank, so none is left.
- **C)** Wrong: `.sum().sum()` adds the counts of both columns, 2 + 2.
- **D)** Wrong: every row has at least one blank, so `.dropna()` keeps none.

---

## <font color='blue'>Topic 2: Decide, Column by Column, Whether to Drop, Fill or Leave Each Blank</font> `32 min`

> <font color='purple'>**What did filling every blank with 0 do to the rating?**</font>

### <font color='green'>Example: the rating</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask: "If half the ratings become 0, roughly what happens to an average near 4.3?"

```python
print(len(df), "rows after dropping blank rows")
print("rating, blanks filled with 0:", round(df["rating"].fillna(0).mean(), 2))
print("rating, blanks left out     :", round(df["rating"].mean(), 2), "from", df["rating"].count(), "ratings")
```

**Output**

```
118 rows after dropping blank rows
rating, blanks filled with 0: 2.4
rating, blanks left out     : 4.35 from 65 ratings
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `.fillna(0)` replaces every blank with 0. A skipped question becomes the worst possible score.
- **Line 3** `.mean()` skips blanks by default, so it averages the 65 real ratings.
- The rating was never 2.4. It was 4.35 from the patients who answered; the other 53 said nothing.

### <font color='green'>Extending it: the wait time</font>

```python
done = df[df["status"] == "completed"]
print("wait, completed visits:", round(done["wait_min"].mean(), 1), "| no-shows filled with 0:", round(df["wait_min"].fillna(0).mean(), 1))
```

**Output**

```
wait, completed visits: 26.3 | no-shows filled with 0: 23.7
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Treating no-shows as "waited 0 minutes" makes the clinics look faster than they are. Leave these blanks: the wait applies only to completed visits.

### <font color='green'>Extending it: the fee, filled from a known source</font>

> <font color='purple'>**When is filling the right choice?**</font>

```python
fee_table = {"Dr. Kulkarni": 600, "Dr. Fernandes": 500, "Dr. Mehta": 700,
             "Dr. Joshi": 400, "Dr. Pillai": 800, "Dr. Sayed": 500}
df["fee_rs"] = df["fee_rs"].fillna(df["doctor"].map(fee_table))
print("fee blanks left:", df["fee_rs"].isna().sum())
```

**Output**

```
fee blanks left: 0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 and 2** Each doctor charges a fixed consultation fee, taken from the clinics' official fee list.
- **Line 3** `.map(fee_table)` looks up each row's doctor in the dictionary. `.fillna()` with a Series fills each blank with the value from the same row.
- Here a fill is safe, because the true value is known. A fill that guesses, like 0 for a rating, changes the answer.

| Column | Why blank | Decision |
|:--|:--|:--|
| every column (2 rows) | empty lines in the export | drop: `.dropna(how="all")` |
| rating | patient skipped the question, or did not come | leave; `.mean()` skips blanks |
| wait_min | patient did not come | leave; there was no wait |
| fee_rs | entry missed for a completed visit | fill from the fee list |

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
s = pd.Series([4.0, None, 5.0, None])
print(s.mean(), s.fillna(0).mean())
```

**Options:**
- A) 2.25 2.25
- B) 4.5 4.5
- C) nan 2.25
- D) 4.5 2.25

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: `.mean()` skips the blanks, so it averages only 4.0 and 5.0.
- **B)** Wrong: after `.fillna(0)` there are four values, 9.0 / 4.
- **C)** Wrong: pandas skips blanks rather than returning nan.
- **D)** Correct: 9.0 / 2 = 4.5 without blanks, 9.0 / 4 = 2.25 with blanks as 0.

---

## <font color='blue'>Topic 3: Find Bookings That Were Entered Twice and Remove the Copies</font> `28 min`

> <font color='purple'>**Were all 118 bookings real?**</font>

### <font color='green'>Example: exact copies and repeated slots</font>

**Predict before running: What will happen?**

```python
print("exact duplicate rows:", df.duplicated().sum())
key = ["patient_id", "doctor", "slot"]
print("same patient, doctor and slot:", df.duplicated(subset=key).sum())
```

**Output**

```
exact duplicate rows: 5
same patient, doctor and slot: 8
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** 5 rows exactly repeat an earlier row, booking ID included: the app saved a double-tap twice.
- **Line 3** `subset=key` compares only those columns. A patient can't see the same doctor twice in the same slot, so these three columns identify one real visit. 8 rows repeat a visit: the 5 exact copies plus 3 more.

### <font color='green'>Extending it: the 3 that aren't exact copies</font>

```python
again = df[df.duplicated(subset=key, keep=False) & ~df.duplicated(keep=False)]
print(again.sort_values("patient_id")[["booking_id", "patient_id", "doctor", "slot", "status"]])
```

**Output**

```
    booking_id patient_id         doctor              slot     status
40      BK4113       P287     Dr. Pillai  2026-11-28 18:15  completed
58      BK4095       P287     Dr. Pillai  2026-11-28 18:15  completed
88      BK4074       P340  Dr. Fernandes  2026-11-01 11:15  completed
119     BK4111       P340  Dr. Fernandes  2026-11-01 11:15  completed
26      BK4104       P503  Dr. Fernandes  2026-11-08 10:00  completed
66      BK4112       P503  Dr. Fernandes  2026-11-08 10:00  completed
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `keep=False` marks every copy, not only the later ones. `~` (not) removes the exact copies, leaving visits that repeat with a **new booking ID**.
- Each pair is one patient who re-booked the same slot, perhaps after a payment error. The booking ID alone would miss these.

### <font color='green'>Extending it: remove the copies</font>

```python
clean = df.drop_duplicates(subset=key, keep="first")
print(len(df), "->", len(clean), "rows |", clean.duplicated(subset=key).sum(), "duplicates left")
```

**Output**

```
118 -> 110 rows | 0 duplicates left
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.drop_duplicates()` keeps one row per visit; `keep="first"` keeps the earliest in the file.
- **Line 2** Always check the result: 0 duplicates left.

> <font color="red">**🎯 Instructor Note**</font> Point out that choosing the subset is a business decision: two bookings by the same patient on different days are not duplicates.

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
u = pd.DataFrame({"id": [1, 2, 3, 4], "p": ["A", "B", "A", "C"], "slot": [9, 9, 9, 10]})
print(u.duplicated().sum(), u.duplicated(subset=["p", "slot"]).sum())
```

**Options:**
- A) 0 1
- B) 1 1
- C) 0 2
- D) 1 0

**Correct Answer:** A

**Explanation:**
- **A)** Correct: every id differs, so no row is an exact copy; A at slot 9 appears twice, so one row repeats on the subset.
- **B)** Wrong: the ids 1 and 3 differ, so the rows are not exact copies.
- **C)** Wrong: only the second A row is marked; the first is kept as the original.
- **D)** Wrong: the subset check ignores id and finds the repeat.

---

## <font color='blue'>Topic 4: Rebuild Last Month's Report and Compare</font> `24 min`

> <font color='purple'>**How much did the shortcuts change the report?**</font>

### <font color='green'>Example: same report, two inputs</font>

**Predict before running: What will happen?**

```python
def report(d, rating):
    c = d[d["status"] == "completed"]
    return {"bookings": len(d), "completed": len(c), "avg_rating": round(rating.mean(), 2),
            "avg_wait_min": round(c["wait_min"].mean(), 1), "revenue_rs": int(c["fee_rs"].sum())}
r0 = raw.dropna(how="all")
before = report(r0, r0["rating"].fillna(0))
after = report(clean, clean["rating"])
print(f"{'':<13}{'last month':>11}{'cleaned':>9}")
for k in before:
    print(f"{k:<13}{before[k]:>11}{after[k]:>9}")
```

**Output**

```
              last month  cleaned
bookings             118      110
completed            106       98
avg_rating           2.4     4.34
avg_wait_min        26.3     26.4
revenue_rs         49400    56400
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 4** One function builds the report, so the only difference is the input.
- **Line 6** Last month: blank rows dropped, ratings filled with 0, missing fees counted as nothing (blank or 0 gives the same sum), duplicates kept.
- **Line 7** Cleaned: duplicates removed, ratings left out when blank, fees filled from the fee list.
- Bookings were overstated by 8, the rating understated by almost 2 points, and revenue understated by ₹7,000. The wait barely changed, because no-show blanks were left alone in both.

<p align="center"><img src="images/clean_01_before_after.png" alt="Three bar panels comparing last month's report with the cleaned data: bookings 118 vs 110, average rating 2.40 vs 4.34, revenue Rs 49,400 vs Rs 56,400" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
v = pd.DataFrame({"fee": [500, 500, None]})
print(v["fee"].sum(), v.drop_duplicates()["fee"].sum())
```

**Options:**
- A) nan 500.0
- B) 1000.0 1000.0
- C) 1000.0 500.0
- D) 500.0 500.0

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: `.sum()` skips blanks, so it doesn't return nan.
- **B)** Wrong: `.drop_duplicates()` removes the second 500 row.
- **C)** Correct: 500 + 500 with the blank skipped, then one 500 after removing the copy.
- **D)** Wrong: before removing duplicates, both 500 rows count.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What goes in this month's report?**</font>

### <font color='green'>Outcome</font>

| Problem | Rows | Decision | Effect |
|:--|:-:|:--|:--|
| Empty lines in the export | 2 | drop | 120 → 118 rows |
| Skipped ratings | 53 | leave blank | rating 2.4 → 4.34 |
| No-show waits | 12 | leave blank | wait 26.3 → 26.4 min (copies removed) |
| Missed fees | 19 | fill from fee list | revenue counted correctly |
| Double-taps and re-bookings | 8 | drop copies | 118 → 110 bookings |

> <font color='green'>**Therefore,**</font> last month's report was wrong because blanks were all treated alike and copies were counted. Asking why each blank exists gave three different answers: leave skipped ratings and no-show waits blank, and fill missing fees from the fee list. Removing 8 repeated visits gives 110 real bookings, a rating of 4.34 instead of 2.4, and revenue of ₹56,400 instead of ₹49,400.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "Leave it blank". Filling it with 0 caused last month's 2.4; filling it with the average would invent 53 opinions that nobody gave.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Detecting missing values | `.isna().sum()` per column, `.isna().all(axis=1)` for empty rows; then check *why* by looking at related columns. |
| Dropping or filling | Drop rows with nothing in them; fill only when the true value is known; leave blanks that carry meaning, since `.mean()` and `.sum()` skip them. |
| Finding and removing duplicates | `.duplicated()` for exact copies; `subset=` for "same real-world event"; `.drop_duplicates()` and check the result. |
| Why cleaning matters | The same report function gave 2.4 or 4.34 depending only on the cleaning. |
| **Practical value** | Doctors, accounts and managers get numbers they can act on. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
