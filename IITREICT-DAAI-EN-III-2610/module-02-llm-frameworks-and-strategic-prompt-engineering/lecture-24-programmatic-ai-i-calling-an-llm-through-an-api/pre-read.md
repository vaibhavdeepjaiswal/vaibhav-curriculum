## <span style="color:#2F7DDE">Academic Session 24: Programmatic AI I: Calling an LLM through an API</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 24: Programmatic AI I: Calling an LLM through an API"]
  Q["<b>The Big Question</b><br/><i>How can a program ask a chatbot a question without anyone typing?</i>"]
  CV["<b>Course use case</b><br/>Analysts send 120 product reviews to an LLM from Python, one call each"]
  RL["<b>Real-world example</b><br/>Ordering lunch at the school canteen with a filled-in order slip"]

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

Have you ever handed over a filled-in slip and got exactly what you wrote back?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the 4 boxes on the canteen order slip.
- <span style="color:#D9660B">**Describe**</span> what happens between handing in a slip and getting lunch.
- <span style="color:#D9660B">**Use**</span> the slip format to write an order for 2 students.
- <span style="color:#D9660B">**Judge**</span> when slips beat ordering out loud at the counter.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> APIs, requests and responses, API keys, LLM Python libraries, and choosing code over chat.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

At lunch, 200 students crowd the school canteen counter. Ms Rao, who runs it, brings in order slips. Each slip has a roll number, a dish, a quantity and a pickup time. The kitchen reads the slips in order and puts each tray out with its slip on top.

An <span style="color:#D9660B">**API**</span> means a fixed way for one program to send a request to another and get a reply.

In your course, you will send prompts to an LLM from Python and read the replies in code.

> <span style="color:#2F7DDE">**Think about it:**</span> Why does the kitchen need the roll number on every slip?

---

### <span style="color:#2F7DDE">The Canteen Slip Puzzle</span>

Here are two filled-in slips.

| Roll number | Dish | Quantity | Pickup |
|:-----------:|:----:|:--------:|:------:|
| 8B-14 | Veg pulao | 1 | 12:40 |
| 8B-15 | Idli plate | 2 | 12:40 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Every slip uses the same 4 boxes.
- The kitchen returns each tray with its own slip.
- A slip with a missing box comes back with a note, not a wrong tray.

Here is how it might start. You do not need to understand it yet.

```python
slip = {"roll": "8B-14", "dish": "Veg pulao", "qty": 1, "pickup": "12:40"}
print(slip["dish"], "x", slip["qty"])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What should the kitchen do with a slip that has no dish written?
> - Why do slips work for 200 students when talking works for 5?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What number of idli plates go out for roll number 8B-15?**
Hint: Read the quantity box.

**2. What could go wrong if the kitchen accepted slips without a roll number?**
Hint: Think about who collects which tray.

**3. When is shouting your order at the counter the faster choice?**
Hint: Think about a day with only 3 students in the queue.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How does a program send a prompt to an LLM and read the reply in code?**</span>
>
> And when does that beat typing into a chat window?
