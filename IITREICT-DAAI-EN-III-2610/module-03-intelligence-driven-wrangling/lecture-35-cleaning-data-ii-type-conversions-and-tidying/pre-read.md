## <span style="color:#2F7DDE">Academic Session 35 - Cleaning Data II: Type Conversions and Tidying</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 35 - Cleaning Data II: Type Conversions and Tidying"]
  Q["<b>The Big Question</b><br/><i>How do you turn messy data into data you can count and compare?</i>"]
  CV["<b>Course use case</b><br/>Analysts fix a 2,000-row sales file whose prices are saved as text, so totals fail"]
  RL["<b>Real-world example</b><br/>A cricket tournament sign-up form full of mixed-up names, fees and team spellings"]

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

Have you ever wondered why a sign-up sheet cannot add up fees typed as "₹300"?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> which of the 4 sign-up columns hold numbers saved as text, like "₹300" and "19 yrs".
- <span style="color:#D9660B">**Explain**</span> why "blue", "Blue " and "BLUE" count as three different teams.
- <span style="color:#D9660B">**Apply**</span> a fix that turns "₹300" into the number 300, so 4 fees add up to ₹1,200.
- <span style="color:#D9660B">**Use**</span> short, clear column names, such as "Name" in place of "What is your full name?".
- <span style="color:#D9660B">**Build**</span> a tidy player sheet that counts the players in each team.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> data types, text and formatting fixes, renaming and reorganising columns, and messy real datasets.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You run a cricket tournament for your housing society. Players sign up through an online form. The replies arrive in a mess. Fees appear as "₹300", "300" and "₹ 300". Team names come in three spellings, and nobody can count players.

A <span style="color:#D9660B">**data type**</span> means what a column holds: numbers, text or dates.

In your course, you will clean real files the same way before you analyse them.

> <span style="color:#2F7DDE">**Think about it:**</span> Why does a computer refuse to add "₹300" and "300" together?

---

### <span style="color:#2F7DDE">The Tournament Sign-Up Puzzle</span>

Here are the first 4 replies, exactly as they arrived.

| What is your full name? | Age | Fee Paid | Team |
|:-----------------------:|:---:|:--------:|:----:|
| `" rohan sharma"` | `19 yrs` | `₹300` | `blue` |
| `"PRIYA NAIR"` | `20` | `300` | `Blue ` |
| `"Aman Verma"` | `19` | `₹300` | `BLUE` |
| `"sneha iyer"` | `21 yrs` | `₹ 300` | `red` |

<span style="color:#D9660B">**What you want to happen:**</span>

- Add the 4 fees and get ₹1,200.
- Write every name and team in one neat style.
- Give each column a short name and a sensible order.

Here is how it might start. You do not need to understand it yet.

```python
sheet["Fee Paid"] = sheet["Fee Paid"].str.replace("₹", "").str.strip().astype(int)
sheet["Team"] = sheet["Team"].str.strip().str.title()
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - How would you turn "19 yrs" into the number 19?
> - Which column should come first in the cleaned sheet, and why?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. If you count the Team column as typed, what total do you get?**
Hint: A computer treats a capital letter or an extra space as a different value.

**2. What short name would you give each of the 4 columns?**
Hint: Pick one or two words a teammate would understand at a glance.

**3. What is the player count for each team after you fix the spellings?**
Hint: Write every team name in one style first, then count.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do you make a computer read "₹ 300" as the number 300?**</span>
>
> And what else in the sheet must change before you can trust its totals?
