## <span style="color:#2F7DDE">Academic Session 23: Structured Prompting: Instructions, Roles, Constraints, Iteration</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 23: Structured Prompting: Instructions, Roles, Constraints, Iteration"]
  Q["<b>The Big Question</b><br/><i>How do you write one request that works the same way every week?</i>"]
  CV["<b>Course use case</b><br/>Analysts reuse one prompt to turn each week's sales numbers into a fixed report"]
  RL["<b>Real-world example</b><br/>A class monitor writing the weekly notice-board update from a fixed template"]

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

Have you ever filled in the same form every week and wished it filled itself?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**List**</span> the 4 parts of the notice-board template.
- <span style="color:#D9660B">**Explain**</span> why a word limit keeps every update the same size.
- <span style="color:#D9660B">**Apply**</span> the template to this week's class news.
- <span style="color:#D9660B">**Critique**</span> a first draft and say what to change in the template.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> instructions, roles, constraints, output format, iteration, and reusable prompt templates.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Kabir is the class monitor. Every Friday he writes the update for the class notice board. One week he wrote a full page, and the next week only two lines. His teacher gives him a template with 4 parts: who is writing, what to include, the limits, and the layout.

A <span style="color:#D9660B">**template**</span> means a fixed outline where only the new details change each time.

In your course, you will build a prompt template that a chatbot fills the same way each week.

> <span style="color:#2F7DDE">**Think about it:**</span> What would change in Kabir's update if the word limit were removed?

---

### <span style="color:#2F7DDE">The Notice-Board Puzzle</span>

Here is Kabir's template.

| Part | What it says |
|:----:|:------------:|
| Role | You are the class monitor of Class 8B |
| Task | Write this week's update from the notes below |
| Limits | 60 words at most, no names of absent students |
| Layout | 3 bullet points: Done, Coming up, Reminder |

<span style="color:#D9660B">**What you want to happen:**</span>

- Every Friday update has the same 3 bullet points.
- No update goes past 60 words.
- Kabir changes only the notes, never the template.

Here is how it might start. You do not need to understand it yet.

```python
template = "You are the class monitor. Notes: {notes}. Max 60 words."
print(template.format(notes="Science test on Monday"))
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which part of the template stops the update from naming absent students?
> - What would Kabir fix after a draft comes out as one long paragraph?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which bullet point would hold "Science test on Monday"?**
Hint: Look at the 3 layout headings.

**2. Why does "60 words at most" work where "keep it short" fails?**
Hint: Think about how two people might read the word "short".

**3. What would you add to the template for a holiday week?**
Hint: Think about a line that says what to write when the notes are empty.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do a role, clear limits and a fixed layout make a chatbot's reply the same shape every time?**</span>
>
> And how do you improve a template after a weak first draft?
