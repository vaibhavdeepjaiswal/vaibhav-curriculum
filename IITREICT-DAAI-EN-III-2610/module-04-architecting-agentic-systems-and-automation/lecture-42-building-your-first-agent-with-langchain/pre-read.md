## <span style="color:#2F7DDE">Academic Session 42: Building Your First Agent with LangChain</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 42: Building Your First Agent with LangChain"]
  Q["<b>The Big Question</b><br/><i>How do ready-made parts help you build an agent and check it works?</i>"]
  CV["<b>Course use case</b><br/>An HR assistant that answers leave and holiday questions"]
  RL["<b>Real-world example</b><br/>Fitting a wardrobe from a flat-pack kit and testing each door"]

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

Have you ever assembled furniture from a kit instead of cutting every plank yourself?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> what a ready-made agent toolkit saves you from building.
- <span style="color:#D9660B">**Apply**</span> the toolkit to build a small assistant.
- <span style="color:#D9660B">**Identify**</span> each decision the assistant made from its record.
- <span style="color:#D9660B">**Determine**</span> whether the assistant passes a set of test questions.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> LangChain, tools, chat models, create_agent, message traces, and test questions.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Mr. Shetty in Mangaluru buys a wardrobe as a flat-pack kit. The hinges, shelves and screws come ready. Mr. Shetty only follows the steps and fits the parts. Afterwards, every door is opened and every drawer pulled. One drawer sticks, so it is fixed before anything goes in.

<span style="color:#D9660B">**LangChain**</span> means a Python toolkit with ready parts for building AI agents.

In your course, you will build an HR assistant with LangChain and test it on real questions.

> <span style="color:#2F7DDE">**Think about it:**</span> Is the wardrobe done when the last screw goes in?

---

### <span style="color:#2F7DDE">The Wardrobe Puzzle</span>

Here is Mr. Shetty's test after assembly.

| Part | Test | Result |
|:----|:----|:-----:|
| Left door | Opens and closes | Pass |
| Right door | Opens and closes | Pass |
| Top drawer | Slides out fully | Pass |
| Bottom drawer | Slides out fully | Fail |
| Shelf | Holds 10 kg | Pass |

<span style="color:#D9660B">**What you want to happen:**</span>

- Use the kit parts instead of making your own.
- Test every part with a clear pass or fail.
- Find the cause of each failure.

Here is how it might start. You do not need to understand it yet.

```python
results = {"left door": True, "right door": True, "top drawer": True, "bottom drawer": False, "shelf": True}
print(sum(results.values()), "of", len(results), [p for p, ok in results.items() if not ok])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Would "4 of 5 passed" tell you which part to fix?
> - Could a test itself be wrong?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What share of the tests passed?**
Hint: Count the passes and divide by five.

**2. What would you check first on the bottom drawer?**
Hint: Think of the order the parts were fitted.

**3. What test would you add for a wardrobe used every day?**
Hint: Think of what happens after a month of use.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do you build an agent from ready parts and prove it works?**</span>
>
> And how do you find which step went wrong when it fails?
