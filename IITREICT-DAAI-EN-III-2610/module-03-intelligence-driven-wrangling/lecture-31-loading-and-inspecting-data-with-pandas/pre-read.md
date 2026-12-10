## <span style="color:#2F7DDE">Academic Session 31: Loading and Inspecting Data with Pandas</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 31: Loading and Inspecting Data with Pandas"]
  Q["<b>The Big Question</b><br/><i>What should you check in a new file before you trust it?</i>"]
  CV["<b>Course use case</b><br/>Analysts open a restaurant dataset and list its problems first"]
  RL["<b>Real-world example</b><br/>A marathon team checking its runner sign-up sheet"]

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

Have you ever filled in a form and typed your age in the wrong box?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Describe**</span> a new sheet by its number of rows and columns.
- <span style="color:#D9660B">**Identify**</span> blank cells and odd entries in a sign-up list.
- <span style="color:#D9660B">**Classify**</span> each column as numbers or text.
- <span style="color:#D9660B">**Summarise**</span> what must be fixed before the sheet is used.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> read_csv, head, info, shape, describe, column types, and spotting data issues.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

A running club in Bhopal is organising a city marathon. Runners sign up on an online form, and the club downloads the answers as a sheet. Before printing race bibs, Farhan looks over the sheet. Two ages are blank, one runner typed "twenty" in the age box, and two people signed up twice.

To <span style="color:#D9660B">**inspect**</span> data means to look at its size, its columns and its first rows before using it.

In your course, you will load a restaurant dataset and inspect it before any analysis.

> <span style="color:#2F7DDE">**Think about it:**</span> Which mistake would cause the most trouble on race day?

---

### <span style="color:#2F7DDE">The Sign-Up Sheet Puzzle</span>

Here are the first five rows of the sheet.

| Runner | Age | Race | T-shirt size |
|:----:|:-----:|:-----:|:-----:|
| Ananya | 24 | 10 km | M |
| Rohit | | 21 km | L |
| Sana | twenty | 10 km | S |
| Vikram | 41 | 42 km | XL |
| Rohit | | 21 km | L |

<span style="color:#D9660B">**What you want to happen:**</span>

- You know the count of rows and columns in the sheet.
- Every blank or odd entry is found before bibs are printed.
- The age column holds only numbers.

Here is how it might start. You do not need to understand it yet.

```python
import pandas as pd
runners = pd.DataFrame({"name": ["Ananya", "Rohit", "Sana"], "age": [24, None, "twenty"]})
print(runners.shape)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which runner appears twice in the five rows?
> - Why can the club not find the average age yet?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What problems can you find in the five rows?**
Hint: Look for blanks, words in a number column and repeats.

**2. Why is "twenty" a problem for a computer but not for a person?**
Hint: Think about adding it to other ages.

**3. What would you check first in a sheet of 5,000 runners?**
Hint: You can't read every row by eye.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**What does a quick inspection tell you about a dataset before any analysis?**</span>
>
> And which problems can it catch that reading the first rows can't?
