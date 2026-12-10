## <span style="color:#2F7DDE">Academic Session 30: From NumPy to Pandas: Series and DataFrames</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 30: From NumPy to Pandas: Series and DataFrames"]
  Q["<b>The Big Question</b><br/><i>How do you keep every number attached to its name?</i>"]
  CV["<b>Course use case</b><br/>Analysts hold sales data as a table with named rows and columns"]
  RL["<b>Real-world example</b><br/>A housing society's register of monthly maintenance dues"]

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

Have you ever seen a register where each row belongs to one family?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Describe**</span> a table as rows, columns and row labels.
- <span style="color:#D9660B">**Identify**</span> which flat a payment belongs to from its label.
- <span style="color:#D9660B">**Explain**</span> why matching by name is safer than matching by position.
- <span style="color:#D9660B">**Calculate**</span> the total dues still unpaid in a small register.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Pandas Series, DataFrames, rows, columns, the index, and building tables from lists and dictionaries.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Mr. Kulkarni keeps the maintenance register for a housing society in Nagpur. Each flat owes ₹2,500 a month. His bank sends a list of payments sorted by date, not by flat. If he copies the amounts down in order, a payment lands against the wrong flat. So he matches every payment by flat number instead.

A <span style="color:#D9660B">**DataFrame**</span> means a table of data in which every row and every column has a name.

In your course, you will hold real business data in DataFrames and match it by name.

> <span style="color:#2F7DDE">**Think about it:**</span> What would happen if two lists were in different orders?

---

### <span style="color:#2F7DDE">The Maintenance Register Puzzle</span>

Here is the register for four flats this month.

| Flat | Owner | Due (₹) | Paid (₹) |
|:----:|:-----:|:-----:|:-----:|
| A-101 | Kulkarni | 2,500 | 2,500 |
| A-102 | Fernandes | 2,500 | 0 |
| B-201 | Siddiqui | 2,500 | 1,500 |
| B-202 | Iyer | 2,500 | 2,500 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Every payment sits next to the right flat.
- You can look up one flat by its number.
- You can find the total still unpaid.

Here is how it might start. You do not need to understand it yet.

```python
import pandas as pd
reg = pd.DataFrame({"flat": ["A-101", "A-102", "B-201", "B-202"], "paid": [2500, 0, 1500, 2500]})
print(reg)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which flats still owe money this month?
> - What label would you use to find a flat fast?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. How much is still unpaid across the four flats?**
Hint: Subtract each flat's payment from ₹2,500, then add.

**2. Why does the flat number work as a label for each row?**
Hint: Ask whether two flats can share one number.

**3. What goes wrong if the bank list is copied down in its own order?**
Hint: The bank sorts by date, not by flat.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How does a table with named rows and columns keep data from getting mixed up?**</span>
>
> And how is it built from the lists and dictionaries you already know?
