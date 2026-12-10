## <span style="color:#2F7DDE">Academic Session 27: Collaborative Analysis: Partnering with an LLM on a Data Task</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 27: Collaborative Analysis: Partnering with an LLM on a Data Task"]
  Q["<b>The Big Question</b><br/><i>How do you work with a helper whose suggestions are fast but sometimes wrong?</i>"]
  CV["<b>Course use case</b><br/>Analysts ask an LLM for SQL and Python, then test it before trusting the result"]
  RL["<b>Real-world example</b><br/>Planning a class bake sale with an elder cousin's price sheet"]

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

Have you ever followed a helpful suggestion and found a mistake only at the end?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Describe**</span> the plan for the bake sale in 4 parts.
- <span style="color:#D9660B">**Trace**</span> how the cousin's sheet works out profit per item.
- <span style="color:#D9660B">**Examine**</span> one row of the sheet against a hand calculation.
- <span style="color:#D9660B">**Justify**</span> a fix to the sheet before the sale day.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> planning with an LLM, writing SQL and Python with help, debugging, and reviewing suggested code.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Class 9A is holding a bake sale for the school library. Arjun's elder cousin makes them a price sheet in a few minutes. The sheet works out the profit for each item. On paper, cupcakes earn ₹12 each. When Arjun checks by hand, the sheet forgot the cost of the paper cups.

A <span style="color:#D9660B">**review**</span> means reading someone's work carefully to find mistakes before you rely on it.

In your course, you will review code an LLM writes before you run it on real data.

> <span style="color:#2F7DDE">**Think about it:**</span> Why did the mistake hide inside a sheet that looked complete?

---

### <span style="color:#2F7DDE">The Bake Sale Puzzle</span>

Here are the costs for one cupcake.

| Item | Cost per cupcake |
|:----:|:----------------:|
| Flour, sugar and butter | ₹10 |
| Icing | ₹3 |
| Paper cup | ₹2 |
| Selling price | ₹25 |

<span style="color:#D9660B">**What you want to happen:**</span>

- The sheet adds every cost before working out profit.
- Arjun checks one row by hand before trusting the rest.
- The class prices items so each one earns money.

Here is how it might start. You do not need to understand it yet.

```python
costs = [10, 3, 2]
print(25 - sum(costs))
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What profit does one cupcake earn after every cost?
> - Which other item might the sheet get wrong the same way?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What profit would 40 cupcakes earn at the true figure?**
Hint: Multiply the true profit per cupcake by 40.

**2. Which question would you ask the cousin about the sheet?**
Hint: Ask which costs each formula adds.

**3. Why check one row by hand instead of all 12 rows?**
Hint: Think about a mistake that repeats in every row.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do you plan, write and check an analysis with an LLM as your partner?**</span>
>
> And how do you catch its mistakes before they reach a result?
