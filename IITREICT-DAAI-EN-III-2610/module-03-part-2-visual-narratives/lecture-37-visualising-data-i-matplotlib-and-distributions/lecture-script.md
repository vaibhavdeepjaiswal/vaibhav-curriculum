# <font color='#1d4ed8'>Lecture Script: Visualising Data I: Matplotlib and Distributions</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Draw a bar chart and a line chart of parcel volumes | Create core plots with Matplotlib | 26 |
| 2 | See the full spread of delivery times, not just the average | Visualise a distribution with histograms and boxplots | 34 |
| 3 | Turn a bare chart into one a manager can read alone | Label and title a chart for clarity | 22 |
| 4 | Read the charts to answer the 3-day question | Read a chart to draw a conclusion | 26 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Learners know pandas loading, filtering and groupby. In Colab, `plt.show()` displays the chart below the cell. Outputs are from Matplotlib 3.11; `tick_labels=` in `plt.boxplot()` needs Matplotlib 3.9 or later (older versions call it `labels=`).

---

## <font color='blue'>Scenario</font>

SwiftShip is a Delhivery-style courier company. It moves parcels from four hubs. The operations team has a sample of 140 parcels booked in November 2026, with the hours each took to deliver.

| parcel_id | booked_on | hub | weight_kg | delivery_hours |
|:--|:--|:--|:-:|:-:|
| DX51043 | 2026-11-01 | Delhi | 5.8 | 36.2 |

> <font color="red">**🎯 Instructor Note**</font> Delhivery is only the setting. Don't say it uses this process or data. The 140 parcels in `data/swiftship_parcels.csv` are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

Marketing wants to advertise "Delivered in 3 days, anywhere we ship". Their reasoning: the average delivery time is 55.5 hours, well under 72. The operations head is not sure, because customer complaints come from a few places, not everywhere.

> <font color='purple'>**Does an average of 55.5 hours mean a 3-day promise is safe?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "The average delivery time is 55.5 hours. What share of parcels do you think take more than 72 hours?" Options: "Almost none", "About 5%", "About 20%", "About half". Give learners 30 seconds to respond in chat. Reveal the answer in Topic 2.

---

## <font color='blue'>What We Will Use</font>

You already know pandas, `.value_counts()` and `.groupby()`. Each Matplotlib function is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `plt.bar()`, `plt.plot()`, `plt.show()` | the two everyday charts |
| 2 | `plt.hist()`, `plt.boxplot()` | how values are spread |
| 3 | `plt.title()`, `plt.xlabel()`, `plt.axvline()`, `plt.legend()` | make it readable |
| 4 | counts behind the chart | check what the eye sees |

---

## <font color='blue'>How: From a Single Average to the Whole Picture</font>

```mermaid
flowchart LR
    A["Topic 1<br>Bar and line"] --> B["Topic 2<br>Histogram and boxplot"]
    B --> C["Topic 3<br>Labels and title"]
    C --> D["Topic 4<br>Read and conclude"]
    D --> E["Closing<br>The 3-day promise"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Draw a Bar Chart and a Line Chart of Parcel Volumes</font> `26 min`

> <font color='purple'>**What are the two charts we use most?**</font>

### <font color='green'>Example: load the parcels</font>

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("swiftship_parcels.csv")
print(df.shape)
print(df.head(3))
print("mean hours:", round(df["delivery_hours"].mean(), 1))
```

**Output**

```
(140, 5)
  parcel_id   booked_on      hub  weight_kg  delivery_hours
0   DX51043  2026-11-01    Delhi        5.8            36.2
1   DX51046  2026-11-01  Kolkata        3.5            23.7
2   DX51059  2026-11-01    Delhi        3.5            48.3
mean hours: 55.5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `matplotlib.pyplot`, imported as `plt`, is Python's standard charting library.
- **Line 6** The average marketing quoted: 55.5 hours.

### <font color='green'>Extending it: a bar chart for categories</font>

**Predict before running: What will happen?**

```python
counts = df["hub"].value_counts()
plt.bar(counts.index, counts.values)
plt.show()
```

**Output**

<p align="center"><img src="images/viz_01_bar.png" alt="Unlabelled bar chart of parcels per hub: Delhi 46, Mumbai 41, Kolkata 28, Guwahati 25" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.value_counts()` gives the parcels per hub, largest first.
- **Line 2** `plt.bar(x, heights)` draws one bar per category: hub names along the bottom, counts as heights.
- **Line 3** `plt.show()` displays the finished chart.
- A bar chart compares amounts across categories. Delhi handles the most parcels; Guwahati the fewest, 25.

### <font color='green'>Extending it: a line chart for change over time</font>

```python
daily = df.groupby("booked_on").size()
plt.figure(figsize=(9, 3.5))
plt.plot(daily.index.str[-2:], daily.values, marker="o")
plt.show()
```

**Output**

<p align="center"><img src="images/viz_02_line.png" alt="Unlabelled line chart of parcels booked per day in November, moving between 1 and 10 with no clear trend" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.size()` counts rows per date.
- **Line 2** `plt.figure(figsize=(width, height))` sets the chart size in inches: wide, for 30 days.
- **Line 3** `plt.plot(x, y)` joins points in order. `.str[-2:]` keeps the day number from "2026-11-01"; `marker="o"` shows each day as a dot.
- A line chart shows change in order. Daily bookings in this sample move between 1 and 10, with no steady rise or fall.

> <font color="red">**🎯 Instructor Note**</font> Point out that neither chart has a title or axis labels yet. Ask: "If I sent the line chart alone, would anyone know what the numbers mean?" Topic 3 fixes this.

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
c = pd.Series(["A", "B", "A"]).value_counts()
print(c.index.tolist(), c.values.tolist())
```

**Options:**
- A) ['A', 'B', 'A'] [1, 1, 1]
- B) ['A', 'B'] [2, 1]
- C) [2, 1] ['A', 'B']
- D) ['B', 'A'] [1, 2]

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: `.value_counts()` lists each value once.
- **B)** Correct: the index holds the values (the bar labels) and `.values` holds the counts (the bar heights), largest first.
- **C)** Wrong: the index is the categories, not the counts.
- **D)** Wrong: `.value_counts()` sorts from the largest count.

---

## <font color='blue'>Topic 2: See the Full Spread of Delivery Times, Not Just the Average</font> `34 min`

> <font color='purple'>**What does an average hide?**</font>

### <font color='green'>Example: a histogram</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to sketch the shape they expect: one hill centred at 55 hours?

```python
plt.hist(df["delivery_hours"], bins=20)
plt.show()
```

**Output**

<p align="center"><img src="images/viz_03_hist.png" alt="Unlabelled histogram of delivery hours: a tall hill between 20 and 65 hours and a second, smaller group spread from about 85 to 135 hours" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `plt.hist()` splits the range of values into 20 equal **bins** and draws one bar per bin; each bar's height is the number of parcels in that range.
- There are two groups: most parcels arrive in 20 to 65 hours, and a separate group takes 85 to 135 hours. The average, 55.5, describes neither group well.

### <font color='green'>Extending it: the numbers behind the shape</font>

```python
h = df["delivery_hours"]
print("mean", round(h.mean(), 1), "| median", round(h.median(), 1))
print("over 72 hours:", (h > 72).sum(), "of", len(h))
```

**Output**

```
mean 55.5 | median 47.6
over 72 hours: 29 of 140
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** The median (the middle value) is 47.6, lower than the mean: the slow group pulls the mean up.
- **Line 3** 29 of 140 parcels, about 21%, took more than 72 hours.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: about 20%, roughly one parcel in five.

### <font color='green'>Extending it: a boxplot per hub</font>

> <font color='purple'>**Is the slow group spread across all hubs?**</font>

```python
hubs = ["Delhi", "Mumbai", "Kolkata", "Guwahati"]
plt.boxplot([df.loc[df["hub"] == x, "delivery_hours"] for x in hubs], tick_labels=hubs)
plt.show()
```

**Output**

<p align="center"><img src="images/viz_04_box.png" alt="Unlabelled boxplot of delivery hours by hub: Delhi, Mumbai and Kolkata boxes sit between about 33 and 59 hours with one high outlier each; the Guwahati box sits between about 90 and 119 hours" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `plt.boxplot()` takes a list of value groups, one per box. The list comprehension builds one group per hub.
- The **box** covers the middle half of the values; the line inside is the median. The **whiskers** reach the most extreme values still close to the box; dots beyond them are **outliers**.
- Delhi, Mumbai and Kolkata boxes sit well below 72 hours, each with one stuck parcel. The whole Guwahati box sits above 80 hours.

| Chart | Shows | Use when |
|:--|:--|:--|
| Histogram | the shape of one set of values | you want to see groups, skew or gaps |
| Boxplot | median, middle half and outliers | you want to compare spreads across groups |

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
s = pd.Series([10, 20, 30, 40, 400])
print(s.mean(), s.median())
```

**Options:**
- A) 30.0 30.0
- B) 100.0 100.0
- C) 100.0 30.0
- D) 30.0 100.0

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: the 400 pulls the mean up.
- **B)** Wrong: the median is the middle value, 30.
- **C)** Correct: the mean is 500 / 5 = 100; the median is the middle of the sorted values, 30.
- **D)** Wrong: the two values are the other way round.

---

## <font color='blue'>Topic 3: Turn a Bare Chart into One a Manager Can Read Alone</font> `22 min`

> <font color='purple'>**What does a chart need before we send it?**</font>

### <font color='green'>Example: the labelled histogram</font>

**Predict before running: What will happen?**

```python
plt.figure(figsize=(9, 4.5))
plt.hist(df["delivery_hours"], bins=20, color="#60a5fa", edgecolor="white")
plt.axvline(72, color="red", linestyle="--", label="3-day promise (72 h)")
plt.axvline(h.mean(), color="black", label=f"mean {h.mean():.0f} h")
plt.title("29 of 140 parcels took longer than 3 days")
plt.xlabel("Delivery time (hours)"); plt.ylabel("Number of parcels")
plt.legend()
plt.show()
```

**Output**

<p align="center"><img src="images/viz_05_labelled.png" alt="Labelled histogram titled 29 of 140 parcels took longer than 3 days, with axes Delivery time in hours and Number of parcels, a dashed red line at the 72-hour promise and a black line at the mean of 55 hours" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `edgecolor="white"` separates the bars so each bin is easy to see.
- **Lines 3 and 4** `plt.axvline(x)` draws a vertical line across the chart. One marks the promise; one marks the mean. Each `label=` feeds the legend.
- **Line 5** The title states the finding, not just the topic.
- **Line 6** Axis labels give the measure and its unit.
- **Line 7** `plt.legend()` explains the two lines.

| Element | Bare chart | Labelled chart |
|:--|:--|:--|
| Title | none | the finding: "29 of 140 parcels took longer than 3 days" |
| Axis labels | none | what is measured, with units |
| Reference lines | none | the 72-hour promise and the mean |
| Legend | none | explains each line |

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
fig, ax = plt.subplots()
ax.set_title("Parcels"); ax.set_xlabel("Hours")
print(ax.get_title(), "|", ax.get_xlabel(), "|", ax.get_ylabel() == "")
plt.close(fig)
```

**Options:**
- A) Parcels | Hours | True
- B) Parcels | Hours | False
- C) Hours | Parcels | True
- D) An error, because the y label was never set

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the title and x label were set; the y label is still empty, so the comparison is True.
- **B)** Wrong: no y label was set, so it is an empty string.
- **C)** Wrong: the title is "Parcels" and the x label is "Hours".
- **D)** Wrong: an unset label is an empty string, not an error.

> <font color="red">**🎯 Instructor Note**</font> Mention that `plt.subplots()` returns a figure and an axes object, and `ax.set_title()` is the same as `plt.title()`. Learners will see both styles in examples online.

---

## <font color='blue'>Topic 4: Read the Charts to Answer the 3-Day Question</font> `26 min`

> <font color='purple'>**What do the charts say about the promise?**</font>

### <font color='green'>Example: check what the boxplot showed</font>

**Predict before running: What will happen?**

```python
over = h > 72
for x in hubs:
    m = df["hub"] == x
    print(f"{x:<9} parcels {m.sum():>2}  median {h[m].median():>5.1f} h  over 72 h: {over[m].sum():>2}")
print("without Guwahati, over 72 h:", over[df["hub"] != "Guwahati"].sum(), "of", (df["hub"] != "Guwahati").sum())
```

**Output**

```
Delhi     parcels 46  median  39.8 h  over 72 h:  1
Mumbai    parcels 41  median  44.8 h  over 72 h:  1
Kolkata   parcels 28  median  50.0 h  over 72 h:  2
Guwahati  parcels 25  median 105.7 h  over 72 h: 25
without Guwahati, over 72 h: 4 of 115
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** For each hub: parcels, median hours and how many missed 72 hours.
- Every Guwahati parcel missed 3 days. Without Guwahati, only 4 of 115 parcels (about 3%) did.
- The charts and the counts agree: the second group in the histogram is the Guwahati box in the boxplot.

How to read a chart, in four steps:

| Step | Question | Here |
|:--|:--|:--|
| 1. What is plotted? | read the title, axes and units | delivery time in hours, number of parcels |
| 2. What is the shape? | one group or several, skew, gaps | two groups |
| 3. What explains it? | split by a category | the slow group is Guwahati |
| 4. Check the numbers | count what you see | 25 of 25 Guwahati parcels over 72 h |

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
t = pd.Series([30, 35, 40, 45, 110])
print((t > 72).mean(), round(t.mean()))
```

**Options:**
- A) 0.8 52
- B) 1 52
- C) 0.2 45
- D) 0.2 52

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: only one value, 110, is over 72.
- **B)** Wrong: that is the count, not the share; `.mean()` of True/False gives a share.
- **C)** Wrong: the mean is 260 / 5 = 52, not 45.
- **D)** Correct: 1 of 5 is over 72 (0.2), and the mean is 52, below 72 even though one value is far above it.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What does operations tell marketing?**</font>

### <font color='green'>Outcome</font>

| Evidence | What it shows |
|:--|:--|
| Average | 55.5 hours: looks safe for a 72-hour promise |
| Histogram | two groups; 29 of 140 parcels (21%) over 72 hours |
| Boxplot by hub | Delhi, Mumbai and Kolkata well under 72 hours; Guwahati entirely above 80 hours |
| Counts | Guwahati 25 of 25 late; the other hubs 4 of 115 |

> <font color='green'>**Therefore,**</font> the average was misleading: one parcel in five would break a "3 days anywhere" promise. The histogram showed a second, slow group and the boxplot showed it is Guwahati. The recommendation: advertise 3-day delivery from Delhi, Mumbai and Kolkata, where 111 of 115 parcels made it in this sample, and investigate the Guwahati route before including it.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Core plots | `plt.bar()` to compare categories, `plt.plot()` for change over time, `plt.show()` to display. |
| Distributions | `plt.hist()` shows the shape of values; `plt.boxplot()` compares medians, spreads and outliers across groups. |
| Labelling | A title that states the finding, axis labels with units, reference lines and a legend. |
| Reading a chart | Read what is plotted, describe the shape, split by a category, then confirm with counts. |
| **Practical value** | The company avoided a promise it would have broken for one parcel in five. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
