# <font color='#1d4ed8'>Lecture Script: Visualising Data II: Seaborn for Relationships and Categories</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Plot one measure against another, coloured by outcome | Use Seaborn for relationship and category plots | 26 |
| 2 | See every pair of measures at once, and their correlations | Plot correlations with scatter and pair plots | 28 |
| 3 | Count members per plan and compare renewal by plan | Compare categories with bar and count plots | 28 |
| 4 | Pick the chart that answers "is it the plan or the habit?" | Choose a chart that fits the question | 26 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Learners know Matplotlib basics (`plt.show()`, titles, labels) and pandas groupby. Seaborn draws on Matplotlib, so the same title and label functions work. Outputs are from Seaborn 0.13.

---

## <font color='blue'>Scenario</font>

FitMode is a Cult.fit-style fitness chain with centres in three cities. It sells three membership plans: Monthly, Quarterly, and a heavily promoted discounted Annual Offer. The retention team has records for 150 members whose plan period just ended.

| member_id | city | plan | age | sessions_per_week | avg_minutes | months_active | renewed |
|:--|:--|:--|:-:|:-:|:-:|:-:|:-:|
| FM7000 | Hyderabad | Quarterly | 46 | 2.6 | 56 | 9 | No |

> <font color="red">**🎯 Instructor Note**</font> Cult.fit is only the setting. Don't say it uses this process or data. The 150 members in `data/fitmode_members.csv` are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

The Annual Offer is FitMode's best-selling plan, but its renewal rate is low. Marketing wants to scrap it. The centre managers disagree: they say members who stop coming don't renew, whatever plan they bought.

> <font color='purple'>**Is the plan the problem, or is it how often members train?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which do you think matters more for renewal?" Options: "The plan type", "Sessions per week", "Age", "Minutes per session". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already know Matplotlib titles and labels, and pandas groupby. Each Seaborn function is explained when we first use it.

| Topic | Tools | Answers |
|:-:|:--|:--|
| 1 | `sns.scatterplot(hue=...)`, `.corr()` | do two measures move together? |
| 2 | `sns.pairplot()`, `sns.heatmap()` | which pairs move together? |
| 3 | `sns.countplot()`, `sns.barplot()` | how many, and what share, per category? |
| 4 | `pd.cut()`, `sns.barplot(hue=...)` | does a difference survive a fair comparison? |

---

## <font color='blue'>How: From a Plan Debate to a Fair Comparison</font>

```mermaid
flowchart LR
    A["Topic 1<br>Scatter"] --> B["Topic 2<br>Pairs and heatmap"]
    B --> C["Topic 3<br>Count and bar"]
    C --> D["Topic 4<br>Choose the chart"]
    D --> E["Closing<br>Plan or habit?"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Plot One Measure Against Another, Coloured by Outcome</font> `26 min`

> <font color='purple'>**Do members who train more stay longer?**</font>

### <font color='green'>Example: load the members</font>

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("fitmode_members.csv")
df["renewed_flag"] = df["renewed"] == "Yes"
print(df.shape)
print(df.head(3).to_string())
```

**Output**

```
(150, 9)
  member_id       city          plan  age  sessions_per_week  avg_minutes  months_active renewed  renewed_flag
0    FM7000  Hyderabad     Quarterly   46                2.6           56              9      No         False
1    FM7001  Hyderabad  Annual Offer   44                0.7           46              4      No         False
2    FM7002  Hyderabad     Quarterly   40                3.5           53              6     Yes          True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Seaborn is imported as `sns` by convention.
- **Line 5** A True/False copy of `renewed`; its mean will be the renewal rate.
- **Line 7** `.to_string()` prints every column without "..." in the middle.

### <font color='green'>Extending it: a scatter plot with colour</font>

**Predict before running: What will happen?**

```python
sns.scatterplot(data=df, x="sessions_per_week", y="months_active", hue="renewed")
plt.title("Members who train more stay longer")
plt.xlabel("Sessions per week"); plt.ylabel("Months active")
plt.show()
```

**Output**

<p align="center"><img src="images/seab_01_scatter.png" alt="Scatter plot of sessions per week against months active, coloured by renewal: points rise from bottom left to top right; non-renewers in blue cluster at low sessions, renewers in orange at higher sessions" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Seaborn takes `data=` (the DataFrame) and column **names** for `x` and `y`. `hue=` colours each point by another column and adds a legend automatically.
- **Lines 2 and 3** Matplotlib's title and label functions work on Seaborn charts.
- The points rise from left to right: more sessions, more months active. Blue (not renewed) gathers below 2.5 sessions a week.

### <font color='green'>Extending it: the correlation numbers</font>

```python
num = ["age", "sessions_per_week", "avg_minutes", "months_active"]
print(df[num].corr().round(2))
```

**Output**

```
                    age  sessions_per_week  avg_minutes  months_active
age                1.00               0.01        -0.14           0.03
sessions_per_week  0.01               1.00         0.09           0.85
avg_minutes       -0.14               0.09         1.00           0.06
months_active      0.03               0.85         0.06           1.00
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `.corr()` gives the **correlation** between each pair of columns: +1 means they rise together perfectly, −1 means one falls as the other rises, 0 means no straight-line link.
- Sessions per week and months active: 0.85, a strong link. Age and minutes per session are near 0 with everything.
- Correlation shows that two measures move together, not that one causes the other.

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
x = pd.Series([1, 2, 3, 4]); y = pd.Series([2, 4, 6, 8]); z = pd.Series([8, 6, 4, 2])
print(round(x.corr(y), 1), round(x.corr(z), 1))
```

**Options:**
- A) 2.0 -2.0
- B) 1.0 1.0
- C) 1.0 -1.0
- D) 0.5 -0.5

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: correlation is always between −1 and +1.
- **B)** Wrong: z falls as x rises, so its correlation is negative.
- **C)** Correct: y rises exactly with x (+1) and z falls exactly as x rises (−1).
- **D)** Wrong: both are perfect straight lines, so the values are ±1.

---

## <font color='blue'>Topic 2: See Every Pair of Measures at Once, and Their Correlations</font> `28 min`

> <font color='purple'>**What if we don't know which pair to plot?**</font>

### <font color='green'>Example: a pair plot</font>

**Predict before running: What will happen?**

```python
sns.pairplot(df, vars=["age", "sessions_per_week", "avg_minutes"], hue="renewed", height=2.4)
plt.show()
```

**Output**

<p align="center"><img src="images/seab_02_pair.png" alt="3 by 3 pair plot of age, sessions per week and average minutes coloured by renewal: only the sessions per week curves on the diagonal separate clearly, with renewers further right; the off-diagonal scatters show no pattern" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `sns.pairplot()` draws a scatter plot for every pair in `vars`. The diagonal shows each measure's distribution as a smooth curve per `hue` group. `height=` sets the size of each panel in inches.
- Only one diagonal panel separates renewers from non-renewers: **sessions per week**. Renewers' curve sits further right.
- The age curves differ a little, but the age scatters show no pattern and the correlation is near 0. With 150 members, small bumps can appear by chance.

### <font color='green'>Extending it: a correlation heatmap</font>

```python
plt.figure(figsize=(6.5, 5))
sns.heatmap(df[num].corr(), annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Correlation between member measures")
plt.show()
```

**Output**

<p align="center"><img src="images/seab_03_heat.png" alt="Correlation heatmap of four member measures: sessions per week and months active at 0.85 in dark red; all other pairs near zero in pale colours" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `sns.heatmap()` colours each cell of a table. `annot=True` writes the numbers in, `fmt=".2f"` shows 2 decimals, and `vmin=-1, vmax=1` fixes the colour scale so 0 is neutral.
- The one dark cell outside the diagonal is sessions per week with months active.

| Chart | Shows | Use when |
|:--|:--|:--|
| Scatter plot | one pair, every point | you know which two measures to compare |
| Pair plot | every pair, every point | you are exploring several measures |
| Heatmap of `.corr()` | every pair, one number each | you want a quick summary of links |

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
g = sns.pairplot(pd.DataFrame({"a": [1, 2, 3], "b": [3, 1, 2], "c": [2, 2, 5]}))
print(g.axes.shape)
plt.close("all")
```

**Options:**
- A) (3, 3)
- B) (3, 2)
- C) (1, 3)
- D) (6, 6)

**Correct Answer:** A

**Explanation:**
- **A)** Correct: with 3 number columns, the pair plot has 3 rows and 3 columns of panels.
- **B)** Wrong: the grid is square, one row and one column per measure.
- **C)** Wrong: every measure gets a row, not just one.
- **D)** Wrong: 3 columns give a 3 by 3 grid.

---

## <font color='blue'>Topic 3: Count Members per Plan and Compare Renewal by Plan</font> `28 min`

> <font color='purple'>**How does each plan do?**</font>

### <font color='green'>Example: a count plot</font>

**Predict before running: What will happen?**

```python
order = ["Monthly", "Quarterly", "Annual Offer"]
sns.countplot(data=df, x="plan", order=order)
plt.title("Members by plan"); plt.xlabel("Plan"); plt.ylabel("Members")
plt.show()
```

**Output**

<p align="center"><img src="images/seab_04_count.png" alt="Count plot of members by plan: Monthly 42, Quarterly 40, Annual Offer 68" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `sns.countplot()` counts rows per category and draws the bars itself: no `.value_counts()` needed. `order=` fixes the bar order.
- The Annual Offer sells most: 68 of 150 members.

### <font color='green'>Extending it: a bar plot of the renewal rate</font>

```python
sns.barplot(data=df, x="plan", y="renewed_flag", order=order)
plt.title("Share of members who renewed, by plan")
plt.xlabel("Plan"); plt.ylabel("Share renewed")
plt.show()
```

**Output**

<p align="center"><img src="images/seab_05_bar.png" alt="Bar plot of share renewed by plan with error bars: Monthly about 0.74, Quarterly about 0.57, Annual Offer about 0.35" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `sns.barplot()` draws the **mean** of `y` for each category. The mean of True/False is the share renewed.
- The black lines are **error bars**: a range showing how uncertain each mean is, given the number of members.
- Annual Offer renews at about 35%, half the Monthly rate. This is the chart marketing is using.

### <font color='green'>Extending it: the numbers behind the bars</font>

```python
for p in order:
    d = df[df["plan"] == p]
    print(f"{p:<13} members {len(d):>2}  renewed {d['renewed_flag'].mean():.0%}  sessions/week {d['sessions_per_week'].mean():.1f}")
```

**Output**

```
Monthly       members 42  renewed 74%  sessions/week 3.2
Quarterly     members 40  renewed 57%  sessions/week 3.1
Annual Offer  members 68  renewed 35%  sessions/week 2.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Annual Offer members also train less: 2.0 sessions a week against about 3 for the others.
- So the plans differ in **two** ways at once. The bar chart alone can't say which one drives renewal.

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
plt.figure()
ax = sns.countplot(x=["A", "B", "A", "C", "A"])
print([int(p.get_height()) for p in ax.patches])
plt.close("all")
```

**Options:**
- A) [1, 1, 3]
- B) [5]
- C) [1, 2, 3]
- D) [3, 1, 1]

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: without `order=`, bars follow the order values first appear: A, B, C.
- **B)** Wrong: there is one bar per category, not one in total.
- **C)** Wrong: B and C appear once each.
- **D)** Correct: A appears 3 times, B once and C once. `ax.patches` holds the bars.

---

## <font color='blue'>Topic 4: Pick the Chart That Answers "Is It the Plan or the Habit?"</font> `26 min`

> <font color='purple'>**How do we compare plans fairly?**</font>

Compare members who train equally often. If plans still differ, the plan matters; if they don't, the habit does.

### <font color='green'>Example: renewal by plan within activity levels</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask: "Among members who train more than 3 times a week, will Annual Offer still renew at half the Monthly rate?"

```python
df["activity"] = pd.cut(df["sessions_per_week"], bins=[0, 2, 3, 10], labels=["2 or fewer", "2 to 3", "over 3"])
sns.barplot(data=df, x="activity", y="renewed_flag", hue="plan", hue_order=order, errorbar=None)
plt.title("Within each activity level, plans renew at similar rates")
plt.xlabel("Sessions per week"); plt.ylabel("Share renewed")
plt.show()
```

**Output**

<p align="center"><img src="images/seab_06_band.png" alt="Grouped bar plot of share renewed by activity level and plan: at 2 or fewer sessions renewal is near zero for every plan; at 2 to 3 sessions all plans are 0.50 to 0.59; above 3 sessions all plans are 0.82 to 0.95" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `pd.cut()` sorts a number column into ranges: up to 2, over 2 up to 3, and over 3 sessions a week.
- **Line 2** `hue="plan"` puts the three plans side by side within each activity level. `errorbar=None` hides the error bars to keep it readable.
- Within each level, the plans look alike. The big jump is between levels, not between plans.

### <font color='green'>Extending it: the table, and the group sizes</font>

```python
t = df.pivot_table(index="plan", columns="activity", values="renewed_flag", aggfunc="mean", observed=True)
print(t.loc[order].round(2))
print(pd.crosstab(df["plan"], df["activity"]).loc[order])
```

**Output**

```
activity      2 or fewer  2 to 3  over 3
plan                                    
Monthly             0.00    0.59    0.95
Quarterly           0.00    0.50    0.82
Annual Offer        0.13    0.53    0.83
activity      2 or fewer  2 to 3  over 3
plan                                    
Monthly                3      17      22
Quarterly              8      10      22
Annual Offer          39      17      12
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `observed=True` keeps only the activity levels that appear in the data.
- **Line 3** `pd.crosstab()` counts members in each plan and level.
- **39 of 68** Annual Offer members train 2 times a week or less, and almost nobody at that level renews on any plan. The Annual Offer's low rate comes from who it attracts and how often they come.
- The "2 or fewer" Monthly and Quarterly rates rest on only 3 and 8 members, so treat them as rough.

Choosing a chart for the question:

| Question | Chart |
|:--|:--|
| Do two measures move together? | scatter plot, with `hue` for an outcome |
| Which of several measures are linked? | pair plot or correlation heatmap |
| How many in each category? | count plot |
| What average or share per category? | bar plot |
| Does a category difference hold within groups? | bar plot with `hue` |
| How are values spread? | histogram or boxplot (previous session) |

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
plt.figure()
ax = sns.barplot(x=["A", "A", "B"], y=[1, 0, 1], errorbar=None)
print([float(p.get_height()) for p in ax.patches])
plt.close("all")
```

**Options:**
- A) [1.0, 1.0]
- B) [0.5, 1.0]
- C) [2.0, 1.0]
- D) [1.0, 0.0, 1.0]

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: A's values are 1 and 0, so its bar is not 1.
- **B)** Correct: a bar plot shows the mean per category: A is (1 + 0) / 2, B is 1.
- **C)** Wrong: that would be a count, as in a count plot.
- **D)** Wrong: there is one bar per category, not per row.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**Should FitMode scrap the Annual Offer?**</font>

### <font color='green'>Outcome</font>

| Chart | Finding |
|:--|:--|
| Scatter and correlation | sessions per week and months active: 0.85 |
| Pair plot and heatmap | age and minutes per session show no link |
| Count plot | Annual Offer is the biggest plan, 68 of 150 |
| Bar plot by plan | Annual Offer renews at 35%, Monthly at 74% |
| Bar plot by plan within activity | at each activity level, plans renew at similar rates |

> <font color='green'>**Therefore,**</font> the Annual Offer is not failing as a plan. It attracts members who come less often: 39 of its 68 members trained twice a week or less, and almost nobody at that level renews on any plan. Members training more than 3 times a week renewed at 82% to 95% on every plan. Instead of scrapping the offer, FitMode should help new Annual Offer members build a habit of more than 2 sessions a week in their first months.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "Sessions per week". The plan only looked important until members were compared at the same activity level.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Seaborn relationship and category plots | Seaborn takes a DataFrame and column names; `hue=` adds a grouping colour and legend. |
| Correlations | `sns.scatterplot()` for one pair, `sns.pairplot()` for all pairs, `sns.heatmap(df.corr(), annot=True)` for a number summary. |
| Comparing categories | `sns.countplot()` counts rows per category; `sns.barplot()` shows a mean per category with error bars. |
| Choosing a chart | Start from the question. To test a category difference fairly, compare within groups using `hue`. |
| **Practical value** | FitMode kept its best-selling plan and focused on what actually predicts renewal. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
