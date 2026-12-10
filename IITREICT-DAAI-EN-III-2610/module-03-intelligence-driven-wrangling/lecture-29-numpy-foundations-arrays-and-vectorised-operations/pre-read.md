## <span style="color:#2F7DDE">Academic Session 29: NumPy Foundations: Arrays and Vectorised Operations</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 29: NumPy Foundations: Arrays and Vectorised Operations"]
  Q["<b>The Big Question</b><br/><i>How do you change every number in a list with one line?</i>"]
  CV["<b>Course use case</b><br/>Analysts apply one formula to thousands of prices or scores at once"]
  RL["<b>Real-world example</b><br/>A sweet shop putting a Diwali discount on its whole price list"]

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

Have you ever watched a shopkeeper change every price tag before a festival?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> how a NumPy array differs from a Python list.
- <span style="color:#D9660B">**Calculate**</span> the discounted price of each sweet in one step.
- <span style="color:#D9660B">**Predict**</span> what multiplying a list by 2 does.
- <span style="color:#D9660B">**Compare**</span> a loop with one line that does the same job.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> NumPy arrays, indexing, vectorised operations, broadcasting, and array metrics such as the mean.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Meera's family runs a sweet shop in Indore. For Diwali, every sweet gets 10% off. Her father rewrites each price by hand, one tag at a time. Meera types the prices into her laptop instead. With one line, the laptop shows every new price together.

An <span style="color:#D9660B">**array**</span> means a row of numbers of one type that can be changed together in one step.

In your course, you will use arrays to apply one formula to thousands of values at once.

> <span style="color:#2F7DDE">**Think about it:**</span> How long would 300 price tags take by hand?

---

### <span style="color:#2F7DDE">The Diwali Price Puzzle</span>

Here is part of the shop's price list, per kilogram.

| Sweet | Price (₹ per kg) |
|:----:|:-----:|
| Kaju katli | 800 |
| Motichoor laddoo | 400 |
| Soan papdi | 320 |
| Milk cake | 650 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Every price drops by 10% in one step.
- The new prices stay in the same order as the sweets.
- The shop can find the average new price without a calculator.

Here is how it might start. You do not need to understand it yet.

```python
import numpy as np
prices = np.array([800, 400, 320, 650])
print(prices * 0.9)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What would `[800, 400] * 2` give with a plain Python list?
> - What is the new price of milk cake?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What is the new price of kaju katli after 10% off?**
Hint: Take 10% of 800, then subtract it.

**2. Why might a plain list not change every price when you multiply it?**
Hint: Think about what "2 times a list" could mean.

**3. What is the average price of the four sweets before the discount?**
Hint: Add the four prices, then divide by 4.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How does an array let one line of code do the work of a whole loop?**</span>
>
> And when would a plain list still be the right choice?
