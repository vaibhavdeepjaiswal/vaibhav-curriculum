# <font color='#1d4ed8'>Lecture Script: MasterClass: AI as a Co-Pilot for Analysis</font>

---

## <font color='blue'>Agenda</font>

The masterclass has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Profile a messy file and let AI write the cleaning code | Use AI-assisted tools and automated frameworks to accelerate data cleaning and pre-processing | 22 |
| 2 | Check every change the AI made, then fix it | Apply a prompt-then-verify habit to AI-cleaned data | 24 |
| 3 | Ask AI for questions, then test them on the data | Use AI to generate data-driven questions and hypotheses | 18 |
| 4 | Ask AI what could explain a result, and find the hidden pattern | Use AI to surface non-obvious patterns worth investigating | 16 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> This is a 90-minute masterclass. Learners have not learned pandas yet. Read each line of code in plain words, and keep the focus on the prompts and the checks.
> Every code output below comes from a real run with pandas 3.0.6. Colab may have an older pandas, so a table can look slightly different, but the numbers will match. AI replies are shown as typical examples. A live assistant's wording will differ.

---

## <font color='blue'>Scenario</font>

It is December at an Urban Company-style home-services app. Let's call it HomeFix. Customers book a technician for AC repair, home cleaning, a salon visit or plumbing, in one of three slots: morning, afternoon or evening.

The operations head wants a one-page review of last week's 150 bookings in Bengaluru, Mumbai, Pune and Delhi:

| Ask | Detail |
|:--|:--|
| Revenue | Total booking value for the week |
| Quality | Average rating out of 5, by city |
| Action | One change that would lift ratings next month |

The export `homeservice_bookings_raw.csv` has 156 rows and 7 columns: `booking_id`, `city`, `service`, `slot`, `price`, `arrival_delay_min` and `rating`. It is messy: city names are typed by hand, some prices carry "₹" or "Rs", some rows appear twice, and some ratings are blank.

> <font color="red">**🎯 Instructor Note**</font> Urban Company is only the setting. Don't say it uses this data. The bookings in `data/homeservice_bookings_raw.csv` are invented for teaching. Upload the file to Colab before the session.

---

## <font color='blue'>Problem Statement</font>

A junior analyst pasted the file into a chat assistant and asked it to "clean this data". The assistant returned five lines of code. They ran with no error, and the cleaned file had no missing ratings. The analyst built the report from it the same evening.

The report said revenue was ₹1,08,029, listed 7 cities, and named Pune the worst city with a rating of 3.83. It proposed retraining every Pune technician. Finance later found the week's bookings were worth ₹1,31,500. "Bombay", "Blr" and "Bangalore" had been counted as separate cities. And Pune's technicians turned out not to be the problem at all.

> <font color='purple'>**How do we use AI to clean and explore data faster, without trusting an answer we have not checked?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "The AI's code ran without an error and left no missing values. Is the data clean?" Options: yes; no; can't tell without checking. Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

AI is a co-pilot here: it drafts, and you check. Each tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | A chat assistant (Gemini in Colab, ChatGPT or Claude), a profiling cell, Google Sheets Data cleanup | let tools find the mess and draft the cleaning code |
| 2 | Before-and-after counts, `value_counts()`, a spot check of one row | prove each change did what it should and nothing else |
| 3 | A question prompt, `groupby`, `corr()` | turn AI's ideas into claims the data can confirm or reject |
| 4 | A "what else could explain this?" prompt, a cross-table | find the pattern hiding behind a simple average |

---

## <font color='blue'>How: Walking Through the HomeFix Review</font>

```mermaid
flowchart LR
    A["Topic 1<br>Profile and AI cleaning"] --> B["Topic 2<br>Verify and fix"]
    B --> C["Topic 3<br>AI questions, tested"]
    C --> D["Topic 4<br>The hidden pattern"]
    D --> E["Closing<br>Draft versus verified"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Profile a Messy File and Let AI Write the Cleaning Code</font> `22 min`

> <font color='purple'>**Before asking AI to clean anything, what exactly is wrong with the file?**</font>

In Cleaning and Organising Data in Google Sheets you used TRIM and removed duplicates by hand. That works for 20 rows. For thousands of rows, tools do the first pass: a **profile** is a short automatic summary of a file, such as its size, its blanks and its repeats.

### <font color='green'>Example: a five-line profile</font>

> <font color='purple'>**How many rows, city spellings, repeats and blanks does the file have?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners how many city spellings they expect for 4 cities. Most say 4 or 5. The answer is 13.

```python
import pandas as pd
df = pd.read_csv("homeservice_bookings_raw.csv")
print(df.shape)
print(df["city"].nunique(), "city spellings")
print(df.duplicated().sum(), "duplicate rows")
print(df["rating"].isna().sum(), "missing ratings")
print(df["price"].head(3).tolist())
```

**Output**

```
(156, 7)
13 city spellings
6 duplicate rows
12 missing ratings
['1299', 'Rs 1099', 'Rs 899']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 and 2** pandas is the Python tool for tables. `read_csv` loads the file into a table called `df`.
- **Line 3** `shape` gives (rows, columns).
- **Lines 4 to 6** Count the different city spellings, the repeated rows and the blank ratings.
- **Line 7** Show the first three prices. "Rs 1099" is text, not a number, the same problem as "₹249.5" in the session on variables and data types.

> <font color='green'>**Result**</font> Four problems, found in seconds: 13 spellings of 4 cities, 6 repeated rows, 12 blank ratings and prices stored as text.

Other automated tools give the same first pass with no code:

| Tool | What it does |
|:--|:--|
| Google Sheets: Data → Data cleanup | suggests fixes, removes duplicates and trims extra spaces |
| A profiling library such as `ydata-profiling` | builds a one-page report of every column |
| Gemini in Colab | reads your table and suggests code in the notebook |

### <font color='green'>Extending it: the cleaning prompt</font>

> <font color='purple'>**What should we send to the AI, and what should we keep back?**</font>

A vague prompt such as "clean this data" makes the AI guess. A good prompt gives the profile, the goal and the limits:

> **Prompt:** I have a pandas table `df` of 156 home-service bookings. Columns: booking_id, city, service, slot, price, arrival_delay_min, rating. Problems: 13 spellings of 4 cities (Bengaluru, Mumbai, Pune, Delhi), 6 duplicate rows, prices such as "Rs 1099" and "₹1,299", 12 blank ratings. Write pandas code to clean it. Explain each line. Don't drop any booking.

> <font color="red">**🎯 Instructor Note**</font> Stress the privacy rule: send column names and the profile, not customer names or phone numbers. Follow your company's AI policy before pasting any real data.

### <font color='green'>Extending it: the AI's code, run as it is</font>

> <font color='purple'>**The assistant returns five lines. What does the table look like after we run them?**</font>

The code below is the kind of answer an assistant often gives to a vague "clean this data" prompt. It is written for this lecture, so every learner starts from the same code.

```python
df = df.drop_duplicates()
df["city"] = df["city"].str.strip().str.title()
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df["rating"] = df["rating"].fillna(df["rating"].mean())
print(df.shape)
print(df.isna().sum().sum(), "missing values left")
```

**Output**

```
(150, 7)
29 missing values left
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Removes the 6 repeated rows: 156 becomes 150.
- **Line 2** Removes extra spaces and turns "pune" and "DELHI" into "Pune" and "Delhi".
- **Line 3** Turns `price` into numbers. `errors="coerce"` means "if a value can't be converted, put a blank (`NaN`) and say nothing".
- **Line 4** Fills each blank rating with the average rating.

> <font color='green'>**Result**</font> It took seconds and ran with no error. But 29 values are now blank that were not blank before. Topic 2 checks where they came from.

### <font color='purple'>Quiz 1</font>

**Question:** What does `pd.to_numeric(df["price"], errors="coerce")` do with the value "Rs 899"?

**Options:**
- A) Turns it into 899
- B) Turns it into a blank (`NaN`) with no warning
- C) Stops with a `ValueError`
- D) Leaves it as the text "Rs 899"

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: it does not remove "Rs". It only converts text that is already a clean number.
- **B)** Correct: `coerce` replaces anything it can't convert with `NaN` and carries on.
- **C)** Wrong: that is the default `errors="raise"`. `coerce` hides the error.
- **D)** Wrong: the column becomes numbers only, so text can't stay.

---

## <font color='blue'>Topic 2: Check Every Change the AI Made, Then Fix It</font> `24 min`

> <font color='purple'>**The code ran. How do we know it did the right thing?**</font>

**Prompt-then-verify** means: let the AI draft, then check each change with a count you can explain. Use the same checks every time:

| Check | Question it answers |
|:--|:--|
| Row count before and after | Did we lose or add rows we should not have? |
| `value_counts()` of a text column | Are there exactly the categories we expect? |
| Blanks before and after | Did a step create new blanks or hide old ones? |
| One row checked by hand | Does a known value come out right? |

### <font color='green'>Example: are there 4 cities now?</font>

> <font color='purple'>**What city names did the AI's code leave?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: more than 4. Ask learners to spot the names that are the same city.

```python
print(df["city"].value_counts())
```

**Output**

```
city
Pune         38
Delhi        38
Bengaluru    23
Mumbai       23
Bombay       14
Blr           7
Bangalore     7
Name: count, dtype: int64
```

#### <font color='#c2410c'>Logic Explanation</font>

- `value_counts()` lists every value and how often it appears.
- Changing the case fixed "pune" and "DELHI", but it can't know that Bombay is Mumbai or that Blr is Bengaluru. That needs business knowledge.
- Any report by city built on this table splits Bengaluru three ways and Mumbai two ways.

### <font color='green'>Extending it: where did 29 blanks come from?</font>

> <font color='purple'>**Which prices did `errors="coerce"` turn into blanks?**</font>

```python
raw = pd.read_csv("homeservice_bookings_raw.csv").drop_duplicates()
ai_price = pd.to_numeric(raw["price"], errors="coerce")
print(ai_price.isna().sum(), "prices turned into NaN")
print(raw.loc[ai_price.isna(), "price"].head(4).tolist())
```

**Output**

```
29 prices turned into NaN
['Rs 1099', 'Rs 899', 'Rs 399', '₹1,299']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Reload the raw file so we can compare it with the AI's result.
- **Line 3** 29 of the 150 prices became blank.
- **Line 4** Every one of them had "Rs" or "₹" in it. These were real sales, and a revenue total skips them without any warning.

### <font color='green'>Extending it: what did filling the ratings hide?</font>

> <font color='purple'>**Filling blanks with the average looks harmless. Is it?**</font>

```python
raw = pd.read_csv("homeservice_bookings_raw.csv").drop_duplicates()
filled = raw["rating"].fillna(raw["rating"].mean())
print(raw.groupby("slot")["rating"].mean().round(2).to_dict())
print(filled.groupby(raw["slot"]).mean().round(2).to_dict())
print(raw[raw["rating"].isna()]["slot"].value_counts().to_dict())
```

**Output**

```
{'Afternoon': 4.33, 'Evening': 3.21, 'Morning': 4.48}
{'Afternoon': 4.33, 'Evening': 3.47, 'Morning': 4.48}
{'Evening': 10, 'Morning': 1}
```

#### <font color='#c2410c'>Logic Explanation</font>

- **Line 3** The evening average from real ratings is 3.21.
- **Line 4** After filling, evening rises to 3.47. Invented ratings of 4.18 have been mixed in.
- **Line 5** 10 of the 11 blank ratings are evening bookings. The blanks are not random, so filling them with the average hides the weak slot.

### <font color='green'>Extending it: the fixed cleaning, with checks</font>

> <font color='purple'>**How do we clean it the right way and prove it?**</font>

> <font color="red">**🎯 Instructor Note**</font> Show learners that we can send this check back to the AI: "Bombay and Blr were missed and 29 prices became NaN. Fix the code." Then run its new code through the same checks.

```python
df = pd.read_csv("homeservice_bookings_raw.csv").drop_duplicates()
city_map = {"Bangalore": "Bengaluru", "Blr": "Bengaluru", "Bombay": "Mumbai"}
df["city"] = df["city"].str.strip().str.title().replace(city_map)
df["price"] = df["price"].str.replace(r"[^0-9]", "", regex=True).astype(int)
print(df.shape)
print(df["city"].value_counts().to_dict())
print(df["price"].min(), df["price"].max(), df["price"].isna().sum())
print(df["rating"].isna().sum(), "ratings still missing, on purpose")
```

**Output**

```
(150, 7)
{'Pune': 38, 'Delhi': 38, 'Bengaluru': 37, 'Mumbai': 37}
399 1499 0
11 ratings still missing, on purpose
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2 and 3** A map from each wrong name to the right one, applied after trimming and fixing case.
- **Line 4** Keep only the digits 0 to 9, so "₹1,299" becomes "1299", then turn it into a whole number.
- **Lines 5 to 8** The checks: 150 rows, exactly 4 cities, prices from ₹399 to ₹1,499 with no blanks, and the 11 blank ratings kept as blanks.

A spot check on one row we know: booking 5021 was "bengaluru" and "Rs 1099" in the raw file.

```python
print(df.loc[df["booking_id"] == 5021, ["city", "price"]])
```

**Output**

```
        city  price
1  Bengaluru   1099
```

> <font color='green'>**Result**</font> Every change is now explained by a count. A blank rating means "the customer did not rate". It is a fact to report, not a gap to fill.

### <font color='purple'>Quiz 2</font>

**Question:** After cleaning, which check would have caught "Bombay" being counted as a separate city?

**Options:**
- A) `df.shape`
- B) `df.isna().sum()`
- C) `df["city"].value_counts()`
- D) `df["price"].min()`

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: the row count stays 150 whether Bombay is fixed or not.
- **B)** Wrong: "Bombay" is not blank, so it is not counted as missing.
- **C)** Correct: it lists every city name, so "Bombay" shows up as a fifth city.
- **D)** Wrong: it checks prices, not cities.

---

## <font color='blue'>Topic 3: Ask AI for Questions, Then Test Them on the Data</font> `18 min`

> <font color='purple'>**The data is clean. What should we ask it?**</font>

AI is good at suggesting questions you might not think of. A **hypothesis** is a guess that the data can confirm or reject, such as "late arrivals get lower ratings".

> **Prompt:** Here are the columns of a clean table of 150 home-service bookings: city, service, slot, price, arrival_delay_min, rating (1 to 5, 11 blank). Suggest 4 hypotheses about what drives the rating. For each one, say which columns would test it.

A typical reply (the exact words will differ):

| # | Hypothesis | Columns to test |
|:-:|:--|:--|
| 1 | One city has lower ratings than the others | city, rating |
| 2 | Customers who pay more expect more, so they rate lower | price, rating |
| 3 | Later arrivals get lower ratings | arrival_delay_min, rating |
| 4 | Some services are rated lower than others | service, rating |

> <font color="red">**🎯 Instructor Note**</font> Ask learners to add a fifth hypothesis in chat before the tests. Point out that AI suggests; only the data decides.

### <font color='green'>Example: test hypothesis 1, by city</font>

> <font color='purple'>**Does one city really have lower ratings?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: Pune is lowest, at 3.79. The count column shows how many ratings each average uses.

```python
print(df.groupby("city")["rating"].agg(["mean", "count"]).round(2))
```

**Output**

```
           mean  count
city                  
Bengaluru  4.36     36
Delhi      4.11     36
Mumbai     4.45     33
Pune       3.79     34
```

#### <font color='#c2410c'>Code Explanation</font>

- `groupby("city")` works like `GROUP BY city` in SQL. It gives one row per city with the average rating and the count of ratings.
- Pune is lowest, by 0.66 below Mumbai. The hypothesis holds, but it does not yet say why.

### <font color='green'>Extending it: test hypotheses 2, 3 and 4</font>

> <font color='purple'>**Do price, delay or service move the rating?**</font>

```python
print(round(df["price"].corr(df["rating"]), 2), "price vs rating")
print(round(df["arrival_delay_min"].corr(df["rating"]), 2), "delay vs rating")
print(df.groupby("service")["rating"].mean().round(2).to_dict())
```

**Output**

```
0.12 price vs rating
-0.83 delay vs rating
{'AC Repair': 4.16, 'Home Cleaning': 4.39, 'Plumbing': 4.04, 'Salon at Home': 4.2}
```

#### <font color='#c2410c'>Logic Explanation</font>

- A **correlation** runs from −1 to +1. Near 0 means no straight-line link, and near −1 means one goes up as the other goes down.
- Hypothesis 2 is rejected: 0.12 is weak, and it is positive, not negative.
- Hypothesis 3 is strongly supported: −0.83. Later arrivals get lower ratings.
- Hypothesis 4 is weak: the services sit between 4.04 and 4.39.

<p align="center"><img src="images/mc_01_delay_vs_rating.png" alt="Scatter plot of arrival delay against rating for 139 rated bookings, coloured by slot: ratings fall from 5 to 2 as delay rises from 0 to 45 minutes, and most evening bookings sit at the high-delay end" width="900"></p>

> <font color='green'>**Result**</font> Of the AI's four hypotheses, the data supports 1 and 3, rejects 2 and gives 4 only weak support. Asking took a minute, and testing took three lines.

### <font color='purple'>Quiz 3</font>

**Question:** Which of these can the HomeFix table test directly?

**Options:**
- A) Bookings with longer arrival delays get lower ratings
- B) Customers rate lower when they are in a bad mood
- C) Technicians who smile get better ratings
- D) Ratings would rise if prices were cut

**Correct Answer:** A

**Explanation:**
- **A)** Correct: both columns, `arrival_delay_min` and `rating`, are in the table.
- **B)** Wrong: there is no column for mood, so the data can't test it.
- **C)** Wrong: there is no column for smiling.
- **D)** Wrong: it asks what would happen after a change that never took place. The data shows only one week's prices, and their link to ratings is weak.

---

## <font color='blue'>Topic 4: Ask AI What Could Explain a Result, and Find the Hidden Pattern</font> `16 min`

> <font color='purple'>**Pune has the lowest rating, and late arrivals get low ratings. Are these two facts the same story?**</font>

A **non-obvious pattern** is one that a single average hides. AI is useful here as a sparring partner: ask it what else could explain a result.

> **Prompt:** Pune's average rating is 3.79, while the other cities are 4.11 to 4.45. Arrival delay has a correlation of −0.83 with rating. What else could explain Pune's low average, other than worse technicians? Suggest checks I can run on columns city, slot and arrival_delay_min.

A typical reply suggests: Pune may have more bookings in a slot where delays are long. Compare the slot mix by city, then compare cities inside the same slot.

### <font color='green'>Example: the slot mix by city</font>

> <font color='purple'>**What share of each city's bookings are in each slot?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to guess Pune's evening share before running. Expected: close to half, against 14% to 21% elsewhere.

```python
mix = pd.crosstab(df["city"], df["slot"], normalize="index") * 100
print(mix.round(0))
```

**Output**

```
slot       Afternoon  Evening  Morning
city                                  
Bengaluru       43.0     14.0     43.0
Delhi           26.0     21.0     53.0
Mumbai          30.0     19.0     51.0
Pune            21.0     47.0     32.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `crosstab` counts bookings for each city and slot pair, like a pivot table. `normalize="index"` turns each row into shares, and `* 100` makes them percentages.
- 47% of Pune's bookings are in the evening, more than double the share in any other city.

### <font color='green'>Extending it: compare cities inside the same slot</font>

> <font color='purple'>**If we compare evening with evening, is Pune still the worst?**</font>

```python
print(df.groupby(["slot", "city"])["rating"].mean().round(2).unstack())
```

**Output**

```
city       Bengaluru  Delhi  Mumbai  Pune
slot                                     
Afternoon       4.50   4.00    4.55  4.12
Evening         3.00   3.29    3.33  3.21
Morning         4.56   4.47    4.58  4.25
```

#### <font color='#c2410c'>Logic Explanation</font>

- In the evening, Pune (3.21) is above Bengaluru (3.00). In the afternoon, Pune (4.12) is above Delhi (4.00).
- In every city, evening is the lowest slot, 1.0 to 1.6 points below morning. The slot matters far more than the city.
- Pune's low overall average comes mostly from its mix: nearly half its bookings fall in the slot with the longest delays.

<p align="center"><img src="images/mc_02_pune_mix.png" alt="Left: share of bookings in the evening slot, Bengaluru 14 percent, Delhi 21, Mumbai 19, Pune 47. Right: average rating by city for all slots, morning, afternoon and evening; Pune is lowest overall but not lowest in the evening, and all cities fall to about 3 in the evening" width="900"></p>

### <font color='green'>Extending it: who did not leave a rating?</font>

> <font color='purple'>**Is there a pattern in the blank ratings too?**</font>

```python
late = df["rating"].isna()
print(late.sum(), "bookings with no rating")
print(round(df.loc[late, "arrival_delay_min"].mean(), 1), "min average delay, not rated")
print(round(df.loc[~late, "arrival_delay_min"].mean(), 1), "min average delay, rated")
```

**Output**

```
11 bookings with no rating
28.0 min average delay, not rated
10.2 min average delay, rated
```

#### <font color='#c2410c'>Logic Explanation</font>

- Customers who did not rate waited 28 minutes on average, nearly 3 times as long as those who rated.
- So the real evening experience is probably worse than 3.21. This is why filling blanks with the average in Topic 1 was harmful.
- This is a pattern worth investigating, not a proof. The next step is to ask the operations team why evening technicians arrive late.

### <font color='purple'>Quiz 4</font>

**Question:** Based on the checks in this topic, which action fits the data best?

**Options:**
- A) Retrain every Pune technician
- B) Raise prices in Pune
- C) Stop taking evening bookings in every city
- D) Find out why evening arrivals run late, in every city, starting with Pune

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: within the same slot, Pune is not the worst city, so the technicians are not the main cause.
- **B)** Wrong: price had a weak link to rating, 0.12, and nothing here suggests a price change.
- **C)** Wrong: evening bookings are real demand. The problem is the delay, not the slot itself.
- **D)** Correct: delay drives ratings (−0.83), evening delays are the longest, and Pune has the most evening bookings.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**What does the verified review tell the operations head?**</font>

```python
evening = df["slot"] == "Evening"
print(evening.sum(), "evening bookings")
print(round(df.loc[evening, "arrival_delay_min"].mean(), 1), "min average evening delay")
print(df.loc[evening, "rating"].isna().sum(), "evening bookings with no rating")
```

**Output**

```
38 evening bookings
27.5 min average evening delay
10 evening bookings with no rating
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** True for each evening booking.
- **Lines 2 to 4** Evening bookings are a quarter of the week (38 of 150). They average 27.5 minutes late and hold 10 of the 11 blank ratings.

### <font color='green'>Outcome</font>

| | Report from unchecked AI cleaning | Verified review |
|:--|:-:|:-:|
| Cities | 7 (Bombay, Blr and Bangalore counted apart) | 4 |
| Prices converted | 121 of 150 (29 became blank) | 150 of 150 |
| Revenue | ₹1,08,029 | ₹1,31,500 |
| Blank ratings | filled with 4.18, so evening looked like 3.47 | kept blank, and evening is 3.21 |
| Pune's low rating | "worse technicians" | 47% of its bookings are in the evening |
| Action | retrain Pune technicians | fix evening arrival delays in every city, starting with Pune |

<p align="center"><img src="images/mc_03_outcome.png" alt="Two bar charts comparing the unchecked AI-cleaned report with the verified review: 7 cities versus 4, and revenue of 1,08,029 rupees versus 1,31,500 rupees" width="900"></p>

> <font color='green'>**Therefore,**</font> AI cut the cleaning and question-finding from hours to minutes. But its first code quietly lost ₹23,471 of revenue, split two cities, and filled in the ratings that pointed to the real problem. Four counts caught all of it. The verified review sends HomeFix after late evening arrivals, which pull down every city, rather than after Pune's technicians.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "can't tell without checking" is the right answer. Code that runs with no blanks left proves only that it ran.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| AI-assisted tools and automated frameworks for cleaning | Profile first: size, repeats, blanks, spellings. Give the AI the profile, the goal and the limits ("don't drop any booking"), never customer details. |
| Prompt-then-verify on AI-cleaned data | Check every change with a count: rows before and after, `value_counts()`, blanks before and after, one row by hand. Watch for quiet tricks such as `errors="coerce"` and filling blanks with the average. |
| AI for questions and hypotheses | Ask for hypotheses with the columns that test each one, then test them: the data supported 2, rejected 1 and gave 1 weak support. |
| AI for non-obvious patterns | Ask "what else could explain this?", then compare like with like. Pune's low average came from its slot mix, and blank ratings came from the longest waits. |
| **Practical value** | AI drafts in minutes and you verify in minutes. Together they give a report the business can act on, such as a ₹1,31,500 revenue figure and one clear fix for ratings. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
