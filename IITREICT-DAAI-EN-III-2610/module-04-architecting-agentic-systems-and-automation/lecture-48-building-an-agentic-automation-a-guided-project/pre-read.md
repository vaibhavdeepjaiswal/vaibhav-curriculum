## <span style="color:#2F7DDE">Academic Session 48: Building an Agentic Automation: A Guided Project</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 48: Building an Agentic Automation: A Guided Project"]
  Q["<b>The Big Question</b><br/><i>How do you scope, build, test and show off one small automation?</i>"]
  CV["<b>Course use case</b><br/>A weekly report that flags stores whose sales dropped sharply"]
  RL["<b>Real-world example</b><br/>A home baker automating the Monday check of flour and sugar stock"]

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

Have you ever started a small project that kept growing until it never finished?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Plan**</span> the scope of one small automation.
- <span style="color:#D9660B">**Apply**</span> agent steps to run it from start to end.
- <span style="color:#D9660B">**Determine**</span> where it works and where it fails.
- <span style="color:#D9660B">**Explain**</span> the finished work in a short project write-up.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> scoping, workflow steps, LangGraph, test weeks, edge cases, and portfolio write-ups.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Ayesha runs a home bakery in Hyderabad. Every Monday, the week's orders are checked against flour, sugar and butter stock. Ayesha wants a phone reminder listing any item that will run short. The first idea was a full shop app. Ayesha cuts it down to one job: the Monday stock check.

<span style="color:#D9660B">**Scope**</span> means the clear edge of a project: what it will do, and what it will not.

In your course, you will scope, build, test and write up one automation of your own.

> <span style="color:#2F7DDE">**Think about it:**</span> Why is the Monday check easier to finish than a shop app?

---

### <span style="color:#2F7DDE">The Bakery Puzzle</span>

Here is Ayesha's stock and the week's need.

| Item | In stock (kg) | Needed this week (kg) | Short? |
|:----|:-----:|:-----:|:-----:|
| Flour | 18 | 25 | Yes |
| Sugar | 12 | 9 | No |
| Butter | 4 | 6 | Yes |
| Cocoa | 2 | 1 | No |

<span style="color:#D9660B">**What you want to happen:**</span>

- Compare stock with the week's need for each item.
- List only the items that will run short.
- Check the list on a week where nothing is short.

Here is how it might start. You do not need to understand it yet.

```python
stock = {"Flour": (18, 25), "Sugar": (12, 9), "Butter": (4, 6), "Cocoa": (2, 1)}
print({k: need - have for k, (have, need) in stock.items() if need > have})
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What should the reminder say when nothing is short?
> - What if the stock for one item was never entered?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. By how much is flour short this week?**
Hint: Subtract the stock from the need.

**2. What is one thing the reminder should not try to do?**
Hint: Think about ordering, paying or planning recipes.

**3. Which three weeks would you test it on?**
Hint: Think of a normal week, a quiet week and a week with a gap.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**What makes a small automation finished, tested and worth showing?**</span>
>
> And how do you say clearly what it cannot do?
