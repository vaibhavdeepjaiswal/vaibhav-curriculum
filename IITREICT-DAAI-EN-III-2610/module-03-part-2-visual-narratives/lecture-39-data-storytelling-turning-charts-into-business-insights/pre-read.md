## <span style="color:#2F7DDE">Academic Session 39: Data Storytelling: Turning Charts into Business Insights</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 39: Data Storytelling: Turning Charts into Business Insights"]
  Q["<b>The Big Question</b><br/><i>How do you turn a chart into a decision people agree on?</i>"]
  CV["<b>Course use case</b><br/>Analysts present one clear finding and one action to a manager"]
  RL["<b>Real-world example</b><br/>A society secretary explaining a higher water bill"]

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

Have you ever sat through a meeting full of charts and left with no decision?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> what a chart shows in one sentence.
- <span style="color:#D9660B">**Plan**</span> a short story of three charts for one audience.
- <span style="color:#D9660B">**Identify**</span> a chart that makes a small change look large.
- <span style="color:#D9660B">**Design**</span> one action that follows from the data.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> insights, action titles, visual stories, misleading axes, clutter, and recommendations.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Mrs. Dsouza is secretary of a housing society in Margao with four towers. The water bill rose this year. At the annual meeting, a member shows a chart with a steep red line. Everyone wants a fixed water cut for all flats. Mrs. Dsouza checks the meter readings tower by tower first.

An <span style="color:#D9660B">**insight**</span> means a finding that tells people what happened, why it matters, and what to do.

In your course, you will turn charts into short stories that lead to one decision.

> <span style="color:#2F7DDE">**Think about it:**</span> Could one tower explain the whole rise?

---

### <span style="color:#2F7DDE">The Water Bill Puzzle</span>

Here is the monthly water use, in thousand litres, for each tower.

| Tower | January | June | November |
|:----:|:-----:|:-----:|:-----:|
| A | 410 | 405 | 412 |
| B | 395 | 400 | 398 |
| C | 420 | 418 | 560 |
| D | 388 | 392 | 390 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Show the total use honestly, with the axis starting at zero.
- Point to the tower where use jumped.
- End with one action the meeting can approve.

Here is how it might start. You do not need to understand it yet.

```python
import matplotlib.pyplot as plt
plt.plot(["Jan", "Jun", "Nov"], [1613, 1615, 1760]); plt.ylim(0, 2000)
plt.title("Total water use rose 9%, almost all in Tower C"); plt.show()
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What would the line look like if the axis started at 1,600?
> - Is a water cut for all four towers fair?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. By what amount did Tower C's use change from June to November?**
Hint: Subtract the June reading from the November reading.

**2. What title would you give a chart of these numbers?**
Hint: Say what happened and where, in one line.

**3. What single action would you propose at the meeting?**
Hint: Think about what could make one tower's use jump.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**What makes a chart honest, clear, and ready to support a decision?**</span>
>
> And how do you move from a finding to a recommendation?
