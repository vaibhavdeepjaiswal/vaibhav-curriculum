## <span style="color:#2F7DDE">Academic Session 41: From LLMs to Agents: The Anatomy of Agency</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 41: From LLMs to Agents: The Anatomy of Agency"]
  Q["<b>The Big Question</b><br/><i>What lets an AI look things up and act, not just reply?</i>"]
  CV["<b>Course use case</b><br/>A support assistant that checks real order and stock data"]
  RL["<b>Real-world example</b><br/>A nephew sorting out a wrong electricity bill step by step"]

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

Have you ever asked someone a question when you needed them to fix a problem?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Differentiate**</span> a single AI reply from an AI that works in steps.
- <span style="color:#D9660B">**Identify**</span> the parts that let an AI act: planning, reasoning, tools and memory.
- <span style="color:#D9660B">**Judge**</span> whether a task needs one reply or a series of steps.
- <span style="color:#D9660B">**Explain**</span> how AI helpers in familiar apps carry out tasks.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> single LLM calls, AI agents, tools, memory, planning, workflows, and agents in real products.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Mrs. Rao in Vijayawada gets an electricity bill twice the usual amount. Mrs. Rao phones a nephew, Kiran. Kiran opens the power company's website, checks the meter readings and compares them with last month. Kiran finds a wrong reading and raises a complaint. Each step depends on what the last one showed.

An <span style="color:#D9660B">**AI agent**</span> means an AI that works in a loop: pick a step, use a tool, check, repeat.

In your course, you will build a small agent that looks up orders and store stock to answer customers.

> <span style="color:#2F7DDE">**Think about it:**</span> Could Kiran have fixed the bill by answering one question?

---

### <span style="color:#2F7DDE">The Bill Puzzle</span>

Here is what Kiran found on the website.

| Month | Meter reading | Units used | Bill (₹) |
|:----:|:-----:|:-----:|:-----:|
| October | 4,210 | 180 | 1,260 |
| November | 4,395 | 185 | 1,295 |
| December | 4,935 | 540 | 3,780 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Find the month that does not fit.
- Check the reading against the meter at home.
- Raise a complaint with the right numbers.

Here is how it might start. You do not need to understand it yet.

```python
readings = [4210, 4395, 4935]
print([b - a for a, b in zip(readings, readings[1:])])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which step needed a tool, like the website or the meter?
> - When did Kiran decide what to do next?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What would December's units be if it matched November?**
Hint: Look at the units used in the two earlier months.

**2. Which of Kiran's steps needed something outside Kiran's own head?**
Hint: Think of the website and the meter.

**3. What did Kiran need to remember from one step to the next?**
Hint: Think of the numbers Kiran compared.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**What does an AI need to work through a task step by step, like Kiran did?**</span>
>
> And when is a single reply enough?
