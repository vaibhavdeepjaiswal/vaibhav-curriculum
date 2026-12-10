# <font color='#1d4ed8'>Lecture Script: Exploratory Data Analysis: An End-to-End Practice</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Load a messy listings file and inspect it before touching anything | Run an end-to-end exploratory data analysis on a real dataset | 24 |
| 2 | Clean the columns, then chart the prices and catch the odd ones | Clean, explore, aggregate, and visualise in one workflow | 30 |
| 3 | Find what moves the price, and what only seems to | Surface the key patterns and questions in the data | 30 |
| 4 | Write the findings as a short data story | Summarise the analysis as a short data story | 24 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> This session uses everything from Modules 3 and 3 Part 2: reading, cleaning, groupby, pivot tables, Matplotlib and Seaborn, and storytelling. Introduce nothing new. Keep asking "what would you check next?" before each step.

---

## <font color='blue'>Scenario</font>

AutoBazaar is a Cars24-style used-car marketplace in five cities. Sellers often ask, "What price should I list my car at?" The product team wants a simple pricing guide. Before anyone builds it, they need to know what the listings data actually says.

| listing_id | brand | model | year | km_driven | fuel | transmission | owners | city | price |
|:--|:--|:--|:-:|:-:|:-:|:-:|:-:|:--|:--|
| AB3174 | Honda | City | 2016 | 104,900 km | Petrol | Automatic | (blank) | Mumbai | ₹4.06 Lakh |

> <font color="red">**🎯 Instructor Note**</font> Cars24 is only the setting. Don't say it uses this process or data. The 150 listings in `data/autobazaar_listings.csv` are invented for teaching, with real-world messiness built in.

---

## <font color='blue'>Problem Statement</font>

You get the raw export of 150 listings and one afternoon. The product lead wants three things by evening: what drives price, what looks wrong in the data, and what still needs answering.

> <font color='purple'>**Can we go from a raw file to a trustworthy short story about used-car prices in one sitting?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Diesel cars in this file have a median price 39% higher than petrol. What is the most likely reason?" Options: "Buyers pay more for diesel", "Diesel models are bigger cars", "Data error", "Can't tell yet". Give learners 30 seconds to respond in chat. Come back to it in Topic 3.

---

## <font color='blue'>What We Will Use</font>

Every tool here is one you have already used. The new part is putting them in order.

| Topic | Tools | EDA step |
|:-:|:--|:--|
| 1 | `read_csv`, `shape`, `head`, `dtypes`, `duplicated` | load and inspect |
| 2 | `.str` methods, `map`, `histplot`, `groupby().transform` | clean and visualise |
| 3 | `corr`, `pivot_table`, `crosstab`, `np.polyfit` | explore and aggregate |
| 4 | a bar chart with an action title, a short write-up | summarise |

---

## <font color='blue'>How: From a Raw Export to a Data Story</font>

```mermaid
flowchart LR
    A["Topic 1<br>Load and inspect"] --> B["Topic 2<br>Clean and chart"]
    B --> C["Topic 3<br>Patterns and questions"]
    C --> D["Topic 4<br>Data story"]
    D --> E["Closing<br>Pricing guide input"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Load a Messy Listings File and Inspect It Before Touching Anything</font> `24 min`

> <font color='purple'>**What is in the file, and what state is it in?**</font>

### <font color='green'>Example: load and look</font>

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
pd.set_option("display.width", 120); pd.set_option("display.max_columns", 12)
raw = pd.read_csv("autobazaar_listings.csv")
print(raw.shape)
print(raw.head(3))
```

**Output**

```
(150, 10)
  listing_id  brand  model  year   km_driven    fuel transmission owners       city       price
0     AB3174  Honda   City  2016  104,900 km  Petrol    Automatic    NaN     Mumbai  ₹4.06 Lakh
1     AB3228   Tata  Nexon  2024   22,400 km  diesel       Manual    NaN  Bengaluru      877000
2     AB3210   Tata  Nexon  2017      100400  Petrol       Manual    1st  Bengaluru  ₹3.73 Lakh
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** Wider display settings so all 10 columns fit on one line.
- **Line 6** Keep the original as `raw`. Every cleaning step later works on a copy, so you can always go back.
- Three rows already show three problems: prices in two formats, kilometres with and without "km", and fuel in mixed case.

### <font color='green'>Extending it: inspect types, formats and gaps</font>

**Predict before running: What will happen?**

```python
print(raw.dtypes.astype(str).to_dict())
print("price samples:", raw["price"].sample(5, random_state=1).tolist())
print("fuel spellings:", raw["fuel"].nunique(), "| owners blank:", raw["owners"].isna().sum(), "| duplicate rows:", raw.duplicated().sum())
```

**Output**

```
{'listing_id': 'str', 'brand': 'str', 'model': 'str', 'year': 'int64', 'km_driven': 'str', 'fuel': 'str', 'transmission': 'str', 'owners': 'str', 'city': 'str', 'price': 'str'}
price samples: ['₹5.33 Lakh', '169000', '₹7.42 Lakh', '₹1.60 Lakh', '₹3.23 Lakh']
fuel spellings: 11 | owners blank: 13 | duplicate rows: 4
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Only `year` is a number. Price and kilometres are text, so no maths works on them yet.
- **Line 2** `sample` with a fixed `random_state` gives the same five rows every time.
- **Line 3** Three fuel types appear as 11 spellings; 13 rows don't say the number of owners; 4 rows are exact repeats.

Write the inspection down before cleaning. This list becomes the "data notes" in the final story.

| Column | Problem | Plan |
|:--|:--|:--|
| price | "₹5.33 Lakh" and "169000" | convert both to lakh rupees |
| km_driven | "77,300 km" and "144500" | keep digits only |
| fuel | 11 spellings of 3 values | strip, lower-case, map |
| owners | 13 blanks | leave blank, report it |
| whole row | 4 duplicates | drop |

> <font color="red">**🎯 Instructor Note**</font> pandas 3 shows text columns as `str`; on pandas 2.x learners will see `object`. Both mean "text".

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
s = pd.Series(["₹5.33 Lakh", "169000", "₹7.42 Lakh"])
print(s.str.contains("Lakh").sum(), len(s) - s.str.contains("Lakh").sum())
```

**Options:**
- A) 3 0
- B) 1 2
- C) 2 1
- D) True False

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: "169000" has no "Lakh".
- **B)** Wrong: the counts are the other way round.
- **C)** Correct: two prices are in lakh format, one is plain rupees.
- **D)** Wrong: `.sum()` of True/False values counts the Trues.

---

## <font color='blue'>Topic 2: Clean the Columns, Then Chart the Prices and Catch the Odd Ones</font> `30 min`

> <font color='purple'>**Once every price is a number, does anything look wrong?**</font>

### <font color='green'>Example: clean in one block</font>

```python
def to_lakh(p):
    p = p.replace("₹", "").replace(",", "").strip()
    return float(p.replace("Lakh", "")) if "Lakh" in p else float(p) / 100000
df = raw.drop_duplicates().copy()
df["price_lakh"] = df["price"].map(to_lakh)
df["km"] = df["km_driven"].str.replace(r"[^0-9]", "", regex=True).astype(int)
df["fuel"] = df["fuel"].str.strip().str.lower().map({"petrol": "Petrol", "diesel": "Diesel", "cng": "CNG"})
df["age"] = 2026 - df["year"]
print(len(df), "listings |", df["fuel"].value_counts().to_dict(), "| price range:", df["price_lakh"].min(), "to", df["price_lakh"].max())
```

**Output**

```
146 listings | {'Diesel': 74, 'Petrol': 56, 'CNG': 16} | price range: 1.48 to 41.1
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** One function handles both formats: "₹5.33 Lakh" becomes 5.33, and "169000" becomes 1.69.
- **Line 6** `[^0-9]` means "anything that is not a digit"; removing it turns "77,300 km" into 77300.
- **Line 7** Strip spaces, lower-case, then map to one clean label. A spelling the map doesn't know would become blank, which is easy to spot.
- **Line 8** Age is easier to reason about than year.
- 146 listings remain. A 41-lakh car in a file of hatchbacks and SUVs is suspicious.

### <font color='green'>Extending it: chart the prices</font>

**Predict before running: What will happen?**

```python
plt.figure(figsize=(9, 3.6))
sns.histplot(df["price_lakh"], bins=30)
plt.title("Most listings are under 10 lakh, but a few sit far to the right")
plt.xlabel("Listed price (lakh rupees)"); plt.ylabel("Listings")
plt.show()
```

**Output**

<p align="center"><img src="images/eda_01_hist.png" alt="Histogram of listed prices: most listings fall between 1.5 and 15 lakh rupees with a peak near 5 lakh, one bar near 16 lakh and one isolated bar at about 41 lakh" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** 30 bins is enough to see the shape and the gap.
- The bar at 41 lakh stands alone. Is it a luxury car, or a typo? You can't tell from price alone; compare it with the same model.

### <font color='green'>Extending it: compare each listing with its own model</font>

```python
df["vs_model"] = df["price_lakh"] / df.groupby("model")["price_lakh"].transform("median")
odd = df[df["vs_model"] > 2.5]
print(odd[["listing_id", "model", "year", "km", "price", "vs_model"]].round(1))
```

**Output**

```
    listing_id   model  year      km        price  vs_model
17      AB3117   Nexon  2017  118500  ₹41.10 Lakh       8.5
130     AB3188  Baleno  2013  133500  ₹14.60 Lakh       3.4
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `transform("median")` gives each row its model's median price, so the division compares like with like.
- **Line 2** 2.5 times the model median is a judgement call. State it in the write-up.
- A 9-year-old Nexon at 8.5 times the Nexon median, and a 13-year-old Baleno at 3.4 times, look like a slipped decimal point (4.11 and 1.46). Hold them out and ask the sellers; don't silently "fix" them.

### <font color='green'>Extending it: the first relationship</font>

```python
clean = df[df["vs_model"] <= 2.5]
sns.scatterplot(data=clean, x="age", y="price_lakh", hue="transmission", alpha=0.8)
plt.title("Older cars list for less; automatics sit higher")
plt.xlabel("Age (years)"); plt.ylabel("Listed price (lakh rupees)")
plt.show()
```

**Output**

<p align="center"><img src="images/eda_02_scatter.png" alt="Scatter of listed price against car age, coloured by transmission: prices fall from about 6 to 16 lakh at 2 to 4 years to about 1.5 to 5 lakh at 12 to 13 years; automatic points are mixed among manual ones" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** 144 listings: 146 minus the 2 held out.
- **Line 2** `alpha=0.8` lets overlapping points show through.
- Price clearly falls with age. The spread at each age is wide because a Swift and an Innova sit on the same chart. The automatic gap is hard to judge by eye; Topic 3 measures it properly.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
t = pd.DataFrame({"m": ["A", "A", "A", "B", "B"], "p": [4, 5, 50, 10, 12]})
print((t["p"] / t.groupby("m")["p"].transform("median")).round(1).tolist())
```

**Options:**
- A) [0.8, 1.0, 10.0, 0.9, 1.1]
- B) [0.2, 0.3, 2.6, 0.5, 0.6]
- C) [0.8, 1.0, 10.0, 0.8, 1.0]
- D) [4, 5, 50, 10, 12]

**Correct Answer:** A

**Explanation:**
- **A)** Correct: model A's median is 5 and model B's is 11, so 50 stands out at 10 times its model.
- **B)** Wrong: that divides by the overall mean, not each model's median.
- **C)** Wrong: B's median is 11, the middle of 10 and 12.
- **D)** Wrong: those are the raw prices before dividing.

---

## <font color='blue'>Topic 3: Find What Moves the Price, and What Only Seems To</font> `30 min`

> <font color='purple'>**How much does a year of age cost, and do fuel and gearbox matter?**</font>

### <font color='green'>Example: the age effect</font>

```python
clean = clean.copy()
clean["rel"] = clean["price_lakh"] / clean.groupby("model")["price_lakh"].transform("max")
fit = np.polyfit(clean["age"], np.log(clean["rel"]), 1)
print("value change per extra year:", round((np.exp(fit[0]) - 1) * 100, 1), "%")
print("age vs km correlation:", round(clean["age"].corr(clean["km"]), 2))
```

**Output**

```
value change per extra year: -10.6 %
age vs km correlation: 0.98
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `rel` is each price as a share of its model's top price, so a Swift and an Innova can share one scale.
- **Line 3** A straight line through the log of `rel` gives a constant percentage change per year.
- **Line 4** Each extra year, a car lists for about 10.6% less.
- **Line 5** Age and kilometres move almost together (0.98). With this data we cannot tell whether buyers pay for age or for kilometres. That is a question for the story, not a finding.

### <font color='green'>Extending it: automatic versus manual, model by model</font>

**Predict before running: What will happen?**

```python
pv = clean.pivot_table(index="model", columns="transmission", values="price_lakh", aggfunc="median").round(2)
pv["auto_premium_%"] = ((pv["Automatic"] / pv["Manual"] - 1) * 100).round(0)
print(pv)
```

**Output**

```
transmission  Automatic  Manual  auto_premium_%
model                                          
Baleno             2.30    4.24           -46.0
City               7.50    6.09            23.0
Creta              6.58    5.20            27.0
Innova             9.95    9.22             8.0
Nexon              3.46    4.90           -29.0
Swift              1.71    2.50           -32.0
XUV500             8.96    6.28            43.0
i20                5.14    3.40            51.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** One row per model, one column per gearbox, median price in each cell.
- The "premium" swings from −46% to +51%. With 12 to 27 listings per model split two ways, a few old automatics in one model flip the sign. Each cell mixes cars of different ages.

### <font color='green'>Extending it: fuel, and the trap behind it</font>

```python
print(clean.groupby("fuel")["price_lakh"].median().round(2).to_dict())
print(pd.crosstab(clean["model"], clean["fuel"]))
```

**Output**

```
{'CNG': 3.84, 'Diesel': 6.35, 'Petrol': 4.58}
fuel    CNG  Diesel  Petrol
model                      
Baleno    3       9       4
City      2      10       9
Creta     2       7      18
Innova    0      19       0
Nexon     2       6       4
Swift     6       3       6
XUV500    0      16       0
i20       1       4      13
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Diesel's median is 39% above petrol's.
- **Line 2** But every Innova and every XUV500, the two most expensive models, is diesel. The fuel gap is partly a model gap.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll here: "Diesel models are bigger cars" is the main reason. Ask how to compare fuel fairly.

### <font color='green'>Extending it: compare at the same model and age</font>

```python
clean["vs_age"] = clean["rel"] / np.exp(np.polyval(fit, clean["age"]))
a = clean.groupby("transmission")["vs_age"].median()
f = clean.groupby("fuel")["vs_age"].median()
print("automatic vs manual, same model and age:", round((a["Automatic"] / a["Manual"] - 1) * 100), "%")
print("fuel vs petrol, same model and age:", ((f / f["Petrol"] - 1) * 100).round(0).to_dict())
```

**Output**

```
automatic vs manual, same model and age: 13 %
fuel vs petrol, same model and age: {'CNG': 0.0, 'Diesel': 8.0, 'Petrol': 0.0}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `vs_age` is each car's price compared with what the age line expects for its model. Above 1 means pricier than expected.
- **Lines 2 to 5** Once model and age are held fixed, automatics list about 13% higher, diesel about 8% higher, and CNG the same as petrol.
- The raw 39% diesel gap shrinks to 8%. Most of it was which models are diesel.

| Pattern | Raw view | Fair view | Status |
|:--|:--|:--|:--|
| Age | price falls with age | about −10.6% per year | finding |
| Gearbox | −46% to +51% by model | automatics about +13% | finding |
| Fuel | diesel +39% | diesel about +8%, CNG 0% | finding |
| Kilometres | — | moves with age (0.98) | open question |

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
u = pd.DataFrame({"model": ["X", "X", "Y", "Y"], "fuel": ["D", "D", "P", "P"], "p": [20, 22, 6, 7]})
print(u.groupby("fuel")["p"].median().to_dict(), pd.crosstab(u["model"], u["fuel"]).values.tolist())
```

**Options:**
- A) {'D': 6.5, 'P': 21.0} [[2, 0], [0, 2]]
- B) {'D': 21.0, 'P': 6.5} [[1, 1], [1, 1]]
- C) {'D': 42, 'P': 13} [[2, 0], [0, 2]]
- D) {'D': 21.0, 'P': 6.5} [[2, 0], [0, 2]]

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: the medians are swapped.
- **B)** Wrong: each model has only one fuel, so the cross-tab has zeros.
- **C)** Wrong: those are sums, not medians.
- **D)** Correct: diesel looks three times pricier, but the cross-tab shows fuel and model never mix, so this data cannot separate them.

---

## <font color='blue'>Topic 4: Write the Findings as a Short Data Story</font> `24 min`

> <font color='purple'>**What would the product lead read in two minutes?**</font>

### <font color='green'>Example: the one chart</font>

**Predict before running: What will happen?**

```python
by_age = clean.groupby("age")["rel"].median()
plt.figure(figsize=(9, 3.8))
plt.bar(by_age.index, by_age.values * 100, color="#60a5fa")
plt.ylim(0, 110); plt.xlabel("Age (years)"); plt.ylabel("% of model's top listed price")
plt.title("A used car loses about a tenth of its listed value each year")
plt.show()
```

**Output**

<p align="center"><img src="images/eda_03_story.png" alt="Bar chart of median price as a percentage of the model's top listed price by car age: about 98 percent at 2 years, falling steadily to about 28 percent at 13 years" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** The median share of the model's top price at each age.
- **Line 4** Bars start at 0 so their heights compare honestly.
- **Line 5** An action title that states the main finding with a number.

### <font color='green'>Extending it: the facts for the data notes</font>

```python
print("listings analysed:", len(clean), "of", len(raw), "| removed duplicates:", len(raw) - len(df), "| held for checking:", len(odd))
print("median price:", round(clean["price_lakh"].median(), 2), "lakh | listings per model:", clean["model"].value_counts().min(), "to", clean["model"].value_counts().max())
print("owners unknown:", clean["owners"].isna().sum())
```

**Output**

```
listings analysed: 144 of 150 | removed duplicates: 4 | held for checking: 2
median price: 5.03 lakh | listings per model: 12 to 27
owners unknown: 12
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Every listing is accounted for: 144 + 4 + 2 = 150.
- **Line 2** Small groups per model are why per-model splits were noisy.
- **Line 3** 12 of the analysed listings don't state owners, so owner count is left out of the analysis.

The short data story for the product lead:

> **AutoBazaar listings: what drives price (144 of 150 listings analysed)**
>
> 1. **Age is the main driver.** A car lists for about 10.6% less with each extra year of age.
> 2. **Automatics list about 13% higher** than manuals of the same model and age.
> 3. **Diesel lists about 8% higher; CNG the same as petrol.** The raw 39% diesel gap mostly reflects that the Innova and XUV500 are diesel-only.
>
> **Data notes:** 4 duplicate rows removed; 2 listings at 3.4 and 8.5 times their model's median held out as likely typos; 12 listings missing owner count.
>
> **Open questions:** Age and kilometres move together (0.98), so we can't yet price kilometres separately. Owner count needs complete data. **Next step:** confirm the two odd prices with sellers, then build the pricing guide on age, gearbox and fuel.

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
p = pd.Series([4.0, 5.0, 6.0, 50.0])
print(p.mean(), p.median(), p[p < 2.5 * p.median()].mean())
```

**Options:**
- A) 5.5 16.25 5.0
- B) 16.25 5.5 5.0
- C) 16.25 5.5 16.25
- D) 5.0 5.5 16.25

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: the mean and median are swapped.
- **B)** Correct: one extreme value pulls the mean to 16.25; the median stays at 5.5; without the 50, the mean is 5.0.
- **C)** Wrong: 50 is above 2.5 × 5.5 = 13.75, so it is filtered out.
- **D)** Wrong: 5.0 is the filtered mean, not the full mean.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What did one afternoon of EDA give the product team?**</font>

### <font color='green'>Outcome</font>

| | Before | After |
|:--|:--|:--|
| Data | 150 rows, prices in two formats, 11 fuel spellings | 144 clean listings, every row accounted for |
| Odd values | hidden in the file | 2 listings held out for sellers to confirm |
| Price drivers | guesses | age −10.6% a year, automatic +13%, diesel +8% |
| Traps avoided | diesel +39%, per-model swings of ±50% | compared at the same model and age |
| Next step | "build a pricing guide" | confirm two prices, then build on age, gearbox and fuel |

> <font color='green'>**Therefore,**</font> a careful order of steps, inspect, clean, chart, compare fairly, then write, turned a messy export into three reliable findings and two honest open questions. The biggest raw difference, diesel at 39% more, turned out to be mostly about which models run on diesel.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| End-to-end EDA on a real dataset | Inspect and write down problems before changing anything; keep the raw data. |
| Clean, explore, aggregate, visualise | One cleaning block, then a histogram to find odd values and a scatter for the first relationship. |
| Key patterns and questions | Compare like with like: within model and age. Label what the data can't separate as an open question. |
| Short data story | Three numbered findings, data notes, open questions and a next step, with one honest chart. |
| **Practical value** | The product team can build a pricing guide on evidence, knowing what is and isn't yet measured. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
