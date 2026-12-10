# <font color='#1d4ed8'>Lecture Script: Data Storytelling: Turning Charts into Business Insights</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Turn a flat national line into a sentence that says something | Turn a chart into a clear business insight | 28 |
| 2 | Build a three-chart story: what happened, where, and why | Structure a short visual narrative for a stakeholder | 28 |
| 3 | Fix a chart that exaggerates and a chart that overwhelms | Avoid misleading or cluttered visuals | 26 |
| 4 | Size the problem and end with one clear action | Present a finding with a recommendation | 26 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Learners know Matplotlib and Seaborn basics, pandas groupby and pivot_table. This session is about what to say with a chart, so keep the focus on titles, choices and sentences rather than new functions.

---

## <font color='blue'>Scenario</font>

MediKart is a Tata 1mg-style online pharmacy delivering in 10 cities. Many customers reorder monthly medicines, so the **repeat rate** (the share of customers who order again within a month) is its main health measure. The analytics team has monthly figures for December 2025 to November 2026.

| city | month | orders | avg_delivery_hours | repeat_pct |
|:--|:--|:-:|:-:|:-:|
| Mumbai | 2025-12 | 4941 | 15.6 | 49.5 |

> <font color="red">**🎯 Instructor Note**</font> Tata 1mg is only the setting. Don't say it uses this process or data. The 120 rows (10 cities × 12 months) in `data/medikart_monthly.csv` are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

Last month's leadership deck had a red chart titled "Repeat customers falling!". It caused alarm, and marketing proposed a national discount for all returning customers. Nobody asked how much the rate had actually fallen, or where.

> <font color='purple'>**What does the data really say, and how do we tell it so the right decision follows?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "A chart's line drops from near the top to near the bottom. What is the smallest real change that could look like this?" Options: "About 50%", "About 20%", "About 5%", "Any change at all". Give learners 30 seconds to respond in chat. Reveal the answer in Topic 3.

---

## <font color='blue'>What We Will Use</font>

You already know line, scatter and bar charts and how to label them. This session adds ways of choosing and saying.

| Topic | Tools | Idea |
|:-:|:--|:--|
| 1 | weighted averages, `pivot_table`, line charts | insight = what + so what + now what |
| 2 | an action title for each chart | context → where → why |
| 3 | `plt.ylim()`, grey plus one highlight colour | honest axes, less clutter |
| 4 | an impact number, an annotated chart | one finding, one recommendation |

---

## <font color='blue'>How: From an Alarming Chart to a Clear Decision</font>

```mermaid
flowchart LR
    A["Topic 1<br>Chart to insight"] --> B["Topic 2<br>Three-chart story"]
    B --> C["Topic 3<br>Honest and clear"]
    C --> D["Topic 4<br>Recommend"]
    D --> E["Closing<br>Right decision"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Turn a Flat National Line into a Sentence That Says Something</font> `28 min`

> <font color='purple'>**How much has the repeat rate really fallen?**</font>

### <font color='green'>Example: the national repeat rate</font>

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("medikart_monthly.csv")
df["repeat_orders"] = df["orders"] * df["repeat_pct"] / 100
nat = df.groupby("month")[["repeat_orders", "orders"]].sum()
nat["repeat_pct"] = (nat["repeat_orders"] / nat["orders"] * 100).round(1)
print(df.shape, df["city"].nunique(), "cities |", df["month"].min(), "to", df["month"].max())
print(nat["repeat_pct"].to_dict())
```

**Output**

```
(120, 6) 10 cities | 2025-12 to 2026-11
{'2025-12': 48.7, '2026-01': 49.9, '2026-02': 48.8, '2026-03': 49.2, '2026-04': 48.3, '2026-05': 49.6, '2026-06': 49.3, '2026-07': 48.5, '2026-08': 48.1, '2026-09': 47.5, '2026-10': 47.4, '2026-11': 48.1}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 4 to 6** A national rate must weight each city by its orders: add up repeat orders and orders, then divide. A plain average of 10 city percentages would treat Jaipur like Delhi.
- The national rate moved from 48.7% to 48.1% in a year, never below 47.4%.

### <font color='green'>Extending it: the honest national chart</font>

**Predict before running: What will happen?**

```python
m = nat.index.str[2:]
plt.figure(figsize=(9, 3.6))
plt.plot(m, nat["repeat_pct"], marker="o")
plt.ylim(0, 60)
plt.title("National repeat rate: 49% to 48% in a year")
plt.ylabel("Repeat customers (%)")
plt.show()
```

**Output**

<p align="center"><img src="images/story_01_national.png" alt="Line chart of the national repeat rate from Dec 2025 to Nov 2026 on a 0 to 60 percent axis: an almost flat line near 48 to 50 percent" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.str[2:]` shortens "2025-12" to "25-12" for the axis.
- **Line 4** `plt.ylim(0, 60)` starts the axis at zero, so the line's height is in proportion to the value.
- Nationally, there is almost no change. But a flat average can hide places that moved a lot in opposite directions, or one place that moved a lot.

### <font color='green'>Extending it: split by city group</font>

```python
two = ["Lucknow", "Jaipur"]
df["group"] = df["city"].isin(two).map({True: "Lucknow + Jaipur", False: "Other 8 cities"})
g = df.pivot_table(index="month", columns="group", values="repeat_pct", aggfunc="mean")
plt.figure(figsize=(9, 3.6))
for col, colour in [("Other 8 cities", "#9ca3af"), ("Lucknow + Jaipur", "#dc2626")]:
    plt.plot(m, g[col], marker="o", color=colour, label=col)
plt.ylim(0, 60); plt.legend(); plt.ylabel("Repeat customers (%)")
plt.title("Repeat rate fell from about 49% to 37% in Lucknow and Jaipur after June")
plt.show()
```

**Output**

<p align="center"><img src="images/story_02_split.png" alt="Line chart on a 0 to 60 percent axis: the other 8 cities stay flat near 49 percent in grey, while Lucknow plus Jaipur in red drops from about 48 percent in June to 36 to 38 percent from August" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Label each row by group. Looking at each city's line (Topic 3) showed that only these two cities changed.
- **Lines 5 and 6** Grey for the comparison, red for the story: the colour tells the reader where to look.
- The title states the finding. A reader who sees only the title still gets the message.

### <font color='green'>Extending it: the numbers for the sentence</font>

```python
before = g.loc["2026-01":"2026-06"].mean().round(1)
after = g.loc["2026-08":"2026-11"].mean().round(1)
print(pd.DataFrame({"Jan-Jun": before, "Aug-Nov": after}))
```

**Output**

```
                  Jan-Jun  Aug-Nov
group                             
Lucknow + Jaipur     48.6     37.0
Other 8 cities       49.0     49.1
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 and 2** Label slices on the month index; July is left out because it was a transition month.
- An insight has three parts:

| Part | Question | Here |
|:--|:--|:--|
| What | What happened? | Repeat rate fell from 48.6% to 37.0% in Lucknow and Jaipur |
| So what | Why does it matter? | Nearly a quarter of repeat customers there stopped reordering; other cities are unchanged |
| Now what | What should we do? | Find what changed in those two cities in July |

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
s = pd.Series([49.0, 48.8, 48.5, 48.1])
print(round(s.iloc[-1] - s.iloc[0], 1), round((s.iloc[-1] - s.iloc[0]) / s.iloc[0] * 100, 1))
```

**Options:**
- A) -0.9 -0.9
- B) -0.9 -1.8
- C) 0.9 1.8
- D) -1.8 -0.9

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: the second number is a percentage of 49.0, not a difference.
- **B)** Correct: a fall of 0.9 percentage points, which is 1.8% of the starting rate.
- **C)** Wrong: the rate fell, so both numbers are negative.
- **D)** Wrong: the two values are the other way round.

> <font color="red">**🎯 Instructor Note**</font> Point out "percentage points" (the difference between two percentages) versus "percent" (a relative change). Mixing them up is a common way to exaggerate.

---

## <font color='blue'>Topic 2: Build a Three-Chart Story: What Happened, Where, and Why</font> `28 min`

> <font color='purple'>**What would a leader need to see, and in what order?**</font>

A short visual narrative for a stakeholder needs three charts at most, each with an **action title** that states its point:

| Step | Chart | Action title |
|:--|:--|:--|
| 1. Context | national line | "National repeat rate: 49% to 48% in a year" |
| 2. Where | split line | "Repeat rate fell from about 49% to 37% in Lucknow and Jaipur after June" |
| 3. Why | scatter of cause | (next) |

### <font color='green'>Example: the "why" chart</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Tell learners that operations confirmed Lucknow and Jaipur moved to a new courier partner in July. Ask: "Which column would show whether that mattered?"

```python
d2 = df[df["city"].isin(two)].copy()
d2["period"] = d2["month"].map(lambda x: "Jul-Nov 2026" if x >= "2026-07" else "Dec 2025-Jun 2026")
for p, colour in [("Dec 2025-Jun 2026", "#9ca3af"), ("Jul-Nov 2026", "#dc2626")]:
    s = d2[d2["period"] == p]
    plt.scatter(s["avg_delivery_hours"], s["repeat_pct"], color=colour, label=p)
plt.xlabel("Average delivery time (hours)"); plt.ylabel("Repeat customers (%)")
plt.title("In Lucknow and Jaipur, slower delivery came with fewer repeat customers")
plt.legend(); plt.show()
```

**Output**

<p align="center"><img src="images/story_03_cause.png" alt="Scatter plot for Lucknow and Jaipur of average delivery hours against repeat percent: grey points before July cluster at 11 to 16 hours and 46 to 51 percent; red points from July cluster at 24 to 32 hours and 35 to 41 percent" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.copy()` makes an independent table, so adding a column doesn't touch `df`.
- **Line 2** Text months compare correctly as text because they are written year first.
- The two periods form two separate clouds: before July, about 14 hours and 48%; after, about 29 hours and 37%.

### <font color='green'>Extending it: the averages behind the clouds</font>

```python
print(d2.groupby("period")[["avg_delivery_hours", "repeat_pct"]].mean().round(1))
```

**Output**

```
                   avg_delivery_hours  repeat_pct
period                                           
Dec 2025-Jun 2026                14.0        48.5
Jul-Nov 2026                     29.0        37.7
```

#### <font color='#c2410c'>Code Explanation</font>

- Delivery time roughly doubled, from 14 to 29 hours, when the courier changed. This doesn't prove the courier caused the drop, but the timing, the place and the size all line up, and nothing changed in the other 8 cities.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
t = pd.DataFrame({"hours": [14, 15, 29, 30], "rep": [49, 48, 37, 36]})
print(t["hours"].corr(t["rep"]) < 0, t.loc[t["hours"] > 20, "rep"].mean())
```

**Options:**
- A) False 36.5
- B) True 42.5
- C) False 48.5
- D) True 36.5

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: as hours rise, the repeat rate falls, so the correlation is negative.
- **B)** Wrong: 42.5 is the mean of all four rows, not only those above 20 hours.
- **C)** Wrong: 48.5 is the mean of the fast rows.
- **D)** Correct: the correlation is negative, and the two slow rows average (37 + 36) / 2 = 36.5.

---

## <font color='blue'>Topic 3: Fix a Chart That Exaggerates and a Chart That Overwhelms</font> `26 min`

> <font color='purple'>**Why did last month's chart cause alarm?**</font>

### <font color='green'>Example: the deck's chart</font>

**Predict before running: What will happen?**

```python
plt.figure(figsize=(9, 3.6))
plt.plot(m, nat["repeat_pct"], marker="o", color="#dc2626")
plt.ylim(47, 50.2)
plt.title("Repeat customers falling!")
plt.show()
```

**Output**

<p align="center"><img src="images/story_04_truncated.png" alt="The same national line on an axis from 47 to 50.2 percent with no axis label: small monthly wiggles look like steep rises and falls, ending far below the start" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** The axis starts at 47, not 0. The same data as the honest chart now swings from top to bottom.
- **Line 4** The title states an emotion, not a number. There is no axis label, so readers can't see that the scale is 3 points tall.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "Any change at all". With a cut axis, even a 1-point wiggle fills the chart.

### <font color='green'>Extending it: the cluttered alternative</font>

> <font color='purple'>**What if we just show every city?**</font>

```python
plt.figure(figsize=(9, 4))
for c in df["city"].unique():
    s = df[df["city"] == c]
    plt.plot(s["month"].str[2:], s["repeat_pct"], marker="o", label=c)
plt.grid(True); plt.legend(ncol=5, fontsize=8)
plt.show()
```

**Output**

<p align="center"><img src="images/story_05_clutter.png" alt="Ten coloured city lines with markers, a full grid and a ten-item legend covering the top of the chart; two lines drop after June but are hard to pick out" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** Ten lines, ten colours, ten sets of markers.
- **Line 5** A full grid and a legend that covers the data.
- The story is in there, but the reader has to match colours to a legend to find it. There is also no title and no axis label, and the axis is cut again.

| Problem | Effect | Fix |
|:--|:--|:--|
| Axis not starting at 0 for a bar or rate | small changes look huge | start at 0, or say clearly that the axis is cut |
| Emotional or empty title | reader is told how to feel, not what happened | action title with the number |
| Many colours | the eye doesn't know where to look | grey for context, one colour for the point |
| Legend far from lines | back-and-forth reading | label lines directly |
| Heavy grid and markers | noise | remove what doesn't help reading |

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
lo, hi = 47, 50.2
print(round((49.9 - lo) / (47.4 - lo), 1), round(49.9 / 47.4, 2))
```

**Options:**
- A) 7.3 1.05
- B) 1.05 7.3
- C) 1.0 1.0
- D) 2.9 0.4

**Correct Answer:** A

**Explanation:**
- **A)** Correct: on the cut axis, the highest point (49.9) stands 7.3 times as tall as the lowest (47.4). The real ratio is only 1.05.
- **B)** Wrong: the two numbers are the other way round.
- **C)** Wrong: the cut axis changes how tall the points look.
- **D)** Wrong: those are the raw distances from 47, not the ratio.

---

## <font color='blue'>Topic 4: Size the Problem and End with One Clear Action</font> `26 min`

> <font color='purple'>**How big is the loss, and what should leadership do?**</font>

### <font color='green'>Example: the impact number</font>

**Predict before running: What will happen?**

```python
late = df[df["city"].isin(two) & (df["month"] >= "2026-07")]
lost = (late["orders"] * (before["Lucknow + Jaipur"] - late["repeat_pct"]) / 100).sum()
print("months:", late["month"].nunique(), "| orders:", late["orders"].sum(), "| repeat orders lost:", round(lost))
```

**Output**

```
months: 5 | orders: 19796 | repeat orders lost: 2143
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** For each month from July, the gap between the old repeat rate (48.6%) and the actual rate, times that month's orders: the repeat orders that would have happened at the old rate.
- About 2,100 repeat orders were lost in five months in two cities. A national discount would spend money in 8 cities where nothing went wrong.

### <font color='green'>Extending it: the one chart for the deck</font>

```python
plt.figure(figsize=(9.5, 3.8))
for c in df["city"].unique():
    s = df[df["city"] == c]
    red = c in two
    plt.plot(m, s["repeat_pct"].values, color="#dc2626" if red else "#d1d5db", linewidth=2.5 if red else 1)
    if red: plt.text(11.15, s["repeat_pct"].values[-1], c, va="center", color="#dc2626")
plt.axvline("26-07", color="black", linestyle=":"); plt.text("26-07", 52, " courier switch", fontsize=10)
plt.ylim(0, 60); plt.ylabel("Repeat customers (%)")
plt.title("Lucknow and Jaipur lost a quarter of repeat customers after the July courier switch")
plt.show()
```

**Output**

<p align="center"><img src="images/story_06_final.png" alt="Ten city lines on a 0 to 60 percent axis: eight thin grey lines stay near 49 percent; Lucknow and Jaipur in thick red, labelled at their ends, drop after a dotted line marked courier switch in July to about 36 to 40 percent" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** Every city is drawn, but only two in colour: context without clutter.
- **Line 6** `plt.text(x, y, words)` labels the red lines at their ends, so no legend is needed. Position 11.15 is just right of the last month.
- **Line 7** A dotted line marks the event, labelled on the chart.
- **Line 9** The title gives the finding and the cause in one sentence.

The message that goes with the chart:

> Repeat customers fell from 48.6% to 37% in Lucknow and Jaipur after their July switch to a new courier, while the other 8 cities held at 49%. Delivery time there doubled, from 14 to 29 hours, and we lost about 2,100 repeat orders in five months. **Recommendation:** hold the new courier to our 14-hour standard in these two cities within 30 days, or switch back, instead of a national discount.

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
msg = {"what": "Repeat rate fell in 2 cities", "so_what": "about 2,100 repeat orders lost", "now_what": ""}
print([k for k, v in msg.items() if not v])
```

**Options:**
- A) []
- B) ['what']
- C) ['now_what']
- D) ['what', 'so_what', 'now_what']

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: an empty string counts as False, so "now_what" is listed.
- **B)** Wrong: "what" has text.
- **C)** Correct: only the recommendation is empty. A finding without a "now what" leaves the stakeholder to guess the action.
- **D)** Wrong: only empty values are listed.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What changed between last month's deck and this one?**</font>

### <font color='green'>Outcome</font>

| | Last month's deck | This deck |
|:--|:--|:--|
| Chart | national line on a 47 to 50 axis | all cities on a 0 to 60 axis, two highlighted |
| Title | "Repeat customers falling!" | "Lucknow and Jaipur lost a quarter of repeat customers after the July courier switch" |
| Scope | the whole country | the two cities that changed |
| Size | not stated | 48.6% to 37%; about 2,100 repeat orders in five months |
| Action | national discount | fix or replace the courier in two cities |

> <font color='green'>**Therefore,**</font> the alarm came from a cut axis and an emotional title, and the proposed national discount would have targeted the wrong problem. Split by city, the data shows a 0.6-point national dip made up of a sharp fall in Lucknow and Jaipur, starting exactly when their courier changed and delivery time doubled. One honest, focused chart with an action title and a recommendation points leadership to a targeted fix.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Chart to insight | Say what happened, why it matters and what to do, with the numbers. |
| A short visual narrative | Context, then where, then why: three charts at most, each with an action title. |
| Avoiding misleading or cluttered visuals | Start rate and bar axes at 0, use grey plus one highlight colour, label lines directly, cut what doesn't help. |
| Finding with a recommendation | Size the impact, then give one specific action with a deadline. |
| **Practical value** | Leadership fixed a courier problem in two cities instead of paying for a national discount. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
