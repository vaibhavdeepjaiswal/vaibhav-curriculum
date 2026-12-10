## <span style="color:#2F7DDE">Academic Session 25: Programmatic AI II: Inputs, Outputs, and Structured Responses</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 25: Programmatic AI II: Inputs, Outputs, and Structured Responses"]
  Q["<b>The Big Question</b><br/><i>How do you turn 120 free-text replies into neat rows a program can use?</i>"]
  CV["<b>Course use case</b><br/>Analysts ask an LLM to return each complaint as JSON with fixed fields"]
  RL["<b>Real-world example</b><br/>A cricket coach copying match score cards into one season table"]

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

Have you ever tried to copy scores from messy notes into a neat table?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the 3 fields on each match score card.
- <span style="color:#D9660B">**Describe**</span> how a fixed card layout makes copying faster.
- <span style="color:#D9660B">**Use**</span> the card fields to fill one row of the season table.
- <span style="color:#D9660B">**Check**</span> a card for a missing or unreadable field.
- <span style="color:#D9660B">**Plan**</span> what to do with a card you cannot read.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> structured inputs, JSON output, parsing, error handling, retries, and looping a call over rows.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Coach Ananya runs the school cricket team. After each match, a player writes the result on a score card. Early cards were scribbled notes, so copying them took an hour. Now every card has 3 boxes: opponent, runs and result. One card came back with coffee spilt on the runs box.

<span style="color:#D9660B">**JSON**</span> means a text format that stores data as named fields, such as "runs": 142.

In your course, you will ask an LLM to reply in JSON and read each reply in Python.

> <span style="color:#2F7DDE">**Think about it:**</span> What should Coach Ananya write in the table for the coffee-stained card?

---

### <span style="color:#2F7DDE">The Score Card Puzzle</span>

Here are 3 of this season's cards.

| Opponent | Runs | Result |
|:--------:|:----:|:------:|
| St. Mary's | 142 | Won |
| City Public | 118 | Lost |
| Green Valley | unreadable | Won |

<span style="color:#D9660B">**What you want to happen:**</span>

- Every card fills one row with the same 3 fields.
- The runs are numbers, so the coach can add them.
- An unreadable card is flagged, not guessed.

Here is how it might start. You do not need to understand it yet.

```python
import json
card = json.loads('{"opponent": "St. Mary\'s", "runs": 142, "result": "Won"}')
print(card["runs"] + 10)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why does the coach want the runs stored as a number, not as text?
> - What would break if one card said "result" and another said "outcome"?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What are the total runs from the two readable cards?**
Hint: Add the runs box of each readable card.

**2. Why is "unreadable" safer than a guessed number in the table?**
Hint: Think about the season total.

**3. What would you do with the Green Valley card to fill the gap?**
Hint: Think about who else saw that match.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do you get an LLM to reply in fixed fields that Python can read?**</span>
>
> And what should your code do when a reply comes back broken?
