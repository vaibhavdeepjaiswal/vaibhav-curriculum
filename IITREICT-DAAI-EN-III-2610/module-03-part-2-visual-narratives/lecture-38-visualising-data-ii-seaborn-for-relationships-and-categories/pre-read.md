## <span style="color:#2F7DDE">Academic Session 38: Visualising Data II: Seaborn for Relationships and Categories</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 38: Visualising Data II: Seaborn for Relationships and Categories"]
  Q["<b>The Big Question</b><br/><i>Do two measures really move together, or does it only look that way?</i>"]
  CV["<b>Course use case</b><br/>Analysts chart links between measures and compare groups fairly"]
  RL["<b>Real-world example</b><br/>An ice-cream cart owner on Puri beach"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ffe0b2,stroke:#ef6c00,color:#4e342e,stroke-width:3px
  classDef ask fill:#e3f2fd,stroke:#1565c0,color:#0d47a1,stroke-width:3px
  classDef val fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever noticed two numbers that seem to rise together?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> whether hot days and ice-cream sales move together.
- <span style="color:#D9660B">**Compare**</span> the sales of different flavours.
- <span style="color:#D9660B">**Determine**</span> which chart answers each question.
- <span style="color:#D9660B">**Judge**</span> whether a difference holds on days of equal heat.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> scatter plots, pair plots, correlation, count plots, bar plots, and choosing a chart.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Salim sells ice cream from a cart on Puri beach. Each evening he writes the day's top temperature and the cups sold. He also notes which flavour each customer picked. His nephew says mango sells best. Salim thinks mango only sells on the hottest days.

A <span style="color:#D9660B">**correlation**</span> means a number that shows how closely two measures rise or fall together.

In your course, you will chart relationships and compare groups with the Seaborn library.

> <span style="color:#2F7DDE">**Think about it:**</span> Does selling more on hot days prove that heat causes the sales?

---

### <span style="color:#2F7DDE">The Ice-Cream Cart Puzzle</span>

Here are five days from Salim's notebook.

| Day | Top temperature (°C) | Cups sold | Most picked flavour |
|:----:|:-----:|:-----:|:-----:|
| Mon | 31 | 48 | Vanilla |
| Tue | 35 | 72 | Mango |
| Wed | 29 | 40 | Chocolate |
| Thu | 37 | 85 | Mango |
| Fri | 32 | 55 | Vanilla |

<span style="color:#D9660B">**What you want to happen:**</span>

- See whether cups sold rise with temperature.
- Count the days each flavour came top.
- Check if mango wins only on the hottest days.

Here is how it might start. You do not need to understand it yet.

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.scatterplot(x=[31, 35, 29, 37, 32], y=[48, 72, 40, 85, 55]); plt.show()
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What shape will the five dots make?
> - On which days did mango come top?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. On the hottest day, what was the count of cups sold?**
Hint: Find the largest temperature first.

**2. Which two flavours each came top on two days?**
Hint: Count each flavour in the last column.

**3. How would you test the claim that mango sells best?**
Hint: Compare flavours on days with similar temperatures.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which chart should you choose for each type of question?**</span>
>
> And how do you compare two groups fairly when something else also differs?
