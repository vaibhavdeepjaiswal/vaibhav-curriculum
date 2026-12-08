## <span style="color:#2F7DDE">Academic Session 16: Making Decisions: Conditionals and Boolean Logic</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 16: Making Decisions: Conditionals and Boolean Logic"]
  Q["<b>The Big Question</b><br/><i>How does a computer pick one action when two or more rules could apply?</i>"]
  CV["<b>Course use case</b><br/>Analysts decide which of 120 payments earn ₹10, ₹25 or ₹50 cashback"]
  RL["<b>Real-world example</b><br/>Choosing what to carry to school from the morning weather"]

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

Have you ever wondered how you decide between an umbrella and a cap in the morning?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the day that needs an umbrella, a raincoat, a cap or nothing extra.
- <span style="color:#D9660B">**Explain**</span> why the rain check must come before the cap check.
- <span style="color:#D9660B">**Determine**</span> Wednesday's item when rain and wind arrive together.
- <span style="color:#D9660B">**Trace**</span> Tuesday's checks one at a time to see which rule wins.
- <span style="color:#D9660B">**Design**</span> a rule list that picks exactly one item for each of the 4 days.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> if, elif, else, and, or, not, indentation, and tracing a decision block.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Tanvi checks the weather app before school each morning. Rain means she carries an umbrella. Rain with strong wind means a raincoat, because umbrellas flip. A hot, dry day means a cap. Last week she checked the cap rule first and got soaked.

A <span style="color:#D9660B">**condition**</span> means a yes-or-no question, such as "Is it raining?".

In your course, you will write the same style of rules to decide which payments earn a reward.

> <span style="color:#2F7DDE">**Think about it:**</span> Why does the order of your questions change the answer?

---

### <span style="color:#2F7DDE">The School Bag Puzzle</span>

Here is Tanvi's weather for four school days.

| Day | Raining? | Windy? | Temperature (°C) |
|:---:|:--------:|:------:|:----------------:|
| Monday | Yes | No | 24 |
| Tuesday | No | No | 35 |
| Wednesday | Yes | Yes | 22 |
| Thursday | No | No | 27 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Carry a raincoat when it is raining and windy, and an umbrella when it only rains.
- Carry a cap when it is dry and 32 °C or hotter.
- Carry nothing extra on any other day.

Here is how it might start. You do not need to understand it yet.

```python
temperature = 35
if temperature >= 32:
    print("Pack a cap")
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why might the last line sit further to the right?
> - What should happen on a cool day of 27 °C?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What does Tanvi carry on Wednesday?**
Hint: Check rain and wind together before you check rain alone.

**2. Which day needs nothing extra?**
Hint: Look for a day with no rain and a temperature under 32 °C.

**3. Tanvi checks the umbrella rule before the raincoat rule. What goes wrong?**
Hint: Ask which rule Wednesday meets first.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can a program ask questions in order and stop at the first rule that fits?**</span>
>
> And how can one question check two facts at once, such as rain and wind?
