## <span style="color:#2F7DDE">Academic Session 34: Cleaning Data I: Missing Values and Duplicates</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 34: Cleaning Data I: Missing Values and Duplicates"]
  Q["<b>The Big Question</b><br/><i>What do you do with blank answers and repeated entries?</i>"]
  CV["<b>Course use case</b><br/>Analysts find and fix gaps and repeats before any analysis"]
  RL["<b>Real-world example</b><br/>A family counting wedding RSVP replies"]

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

Have you ever counted replies and found the same guest twice?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the blank answers in a reply list.
- <span style="color:#D9660B">**Judge**</span> whether to remove a blank row or fill it.
- <span style="color:#D9660B">**Determine**</span> which guests replied more than once.
- <span style="color:#D9660B">**Explain**</span> why a wrong count costs money.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> missing values, dropping and filling, duplicate rows, and why cleaning comes first.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Meera's family in Indore is planning her brother's wedding. Guests reply on an online form. A few guests leave the meal choice blank. Others press Submit twice. The caterer charges for each plate, so the count must be right.

A <span style="color:#D9660B">**missing value**</span> means a cell with no answer in it.

In your course, you will find and fix blanks and repeats before you analyse data.

> <span style="color:#2F7DDE">**Think about it:**</span> Should a blank meal choice count as veg, non-veg, or neither?

---

### <span style="color:#2F7DDE">The RSVP Puzzle</span>

Here are six replies from the form.

| Guest | Coming? | Adults | Meal |
|:----:|:-----:|:-----:|:-----:|
| Sharma family | Yes | 4 | Veg |
| Rao family | Yes | 2 | (blank) |
| Sharma family | Yes | 4 | Veg |
| Khan family | Yes | 3 | Non-veg |
| Iyer family | (blank) | (blank) | (blank) |
| Das family | Yes | 2 | Veg |

<span style="color:#D9660B">**What you want to happen:**</span>

- Each family is counted once.
- A family with no answers at all is followed up, not counted.
- A blank meal choice gets a sensible default.

Here is how it might start. You do not need to understand it yet.

```python
import pandas as pd
r = pd.DataFrame({"guest": ["Sharma", "Rao", "Sharma"], "adults": [4, 2, 4]})
print(r.duplicated().sum(), r.drop_duplicates()["adults"].sum())
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What is the adult count once repeats are removed?
> - What meal should the Rao family get?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What plate count does the raw list suggest, and what is the real count?**
Hint: Add the adults column, then remove the repeat.

**2. Should the Iyer row be removed or filled?**
Hint: Count the blank answers in its row.

**3. What could go wrong if every blank meal becomes veg?**
Hint: Think about who might have wanted non-veg.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When should a blank be removed, and when should it be filled?**</span>
>
> And how do you know a repeated row is truly the same entry?
