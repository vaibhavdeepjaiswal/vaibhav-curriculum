## <span style="color:#2F7DDE">Academic Session 37: Visualising Data I: Matplotlib and Distributions</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 37: Visualising Data I: Matplotlib and Distributions"]
  Q["<b>The Big Question</b><br/><i>What can a picture of the numbers show that an average cannot?</i>"]
  CV["<b>Course use case</b><br/>Analysts chart how values spread before trusting a single number"]
  RL["<b>Real-world example</b><br/>A tuition teacher looking at a class's test marks"]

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

Have you ever heard "the class average is 60" and wondered who scored what?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> two groups of students hidden behind one average.
- <span style="color:#D9660B">**Compare**</span> the spread of marks in two batches.
- <span style="color:#D9660B">**Explain**</span> what a chart title and axis labels add.
- <span style="color:#D9660B">**Judge**</span> which students need extra help, using a chart.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> bar and line charts, histograms, boxplots, chart labels, and reading a chart.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Mr. Bose runs evening maths tuition in Siliguri. The morning and evening batches took the same test. Both batches have an average of 60 out of 100. Mr. Bose sketches the marks on squared paper. The morning batch sits near 60. The evening batch has a cluster near 35 and another near 85.

A <span style="color:#D9660B">**distribution**</span> means how the values are spread out, from the lowest to the highest.

In your course, you will chart distributions before you trust an average.

> <span style="color:#2F7DDE">**Think about it:**</span> Would both batches need the same revision plan?

---

### <span style="color:#2F7DDE">The Two Batches Puzzle</span>

Here are six marks from each batch.

| Student | Morning batch | Evening batch |
|:----:|:-----:|:-----:|
| 1 | 58 | 32 |
| 2 | 62 | 88 |
| 3 | 55 | 36 |
| 4 | 64 | 84 |
| 5 | 60 | 35 |
| 6 | 61 | 85 |

<span style="color:#D9660B">**What you want to happen:**</span>

- See at a glance how each batch's marks are spread.
- Spot the students who scored below 40.
- Show the result to parents on one clear chart.

Here is how it might start. You do not need to understand it yet.

```python
import matplotlib.pyplot as plt
plt.hist([32, 88, 36, 84, 35, 85], bins=6)
plt.show()
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What shape would the morning batch make?
> - What would a parent need written on the chart?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What is the average of each batch's six marks?**
Hint: Add each column and divide by 6.

**2. Which batch has students below 40, and what is their count?**
Hint: Read down the evening column.

**3. Why does the same average need two different plans?**
Hint: Picture where the marks sit on a line from 0 to 100.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When can an average be trusted, and when must you look at the whole spread?**</span>
>
> And what makes a chart readable without you there to explain it?
