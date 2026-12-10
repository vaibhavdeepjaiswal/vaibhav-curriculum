## <span style="color:#2F7DDE">Academic Session 33: Filtering, Sorting, and Deriving Columns</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 33: Filtering, Sorting, and Deriving Columns"]
  Q["<b>The Big Question</b><br/><i>How do you go from a long list to the one answer you need?</i>"]
  CV["<b>Course use case</b><br/>Analysts filter, sort and add new columns to answer business questions"]
  RL["<b>Real-world example</b><br/>A student choosing a phone from a comparison list"]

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

Have you ever compared phones and lost track of which one was cheapest?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the phones that fit a budget and a storage need.
- <span style="color:#D9660B">**Plan**</span> the order of steps that leads to one choice.
- <span style="color:#D9660B">**Calculate**</span> a new number, price per GB, for each phone.
- <span style="color:#D9660B">**Judge**</span> which phone gives the most value for money.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> filtering, sorting, derived columns, and chaining steps together.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Kavya has saved ₹20,000 for a new phone. Her cousin sends a list of six phones from a shop in Ranchi. She wants at least 128 GB of storage and the longest battery life she can get. She crosses out phones, then puts the rest in order. Last, she works out the price of each GB of storage.

A <span style="color:#D9660B">**derived column**</span> means a new column worked out from columns you already have.

In your course, you will filter, sort and derive columns to answer business questions.

> <span style="color:#2F7DDE">**Think about it:**</span> Which step should come first: crossing out or ordering?

---

### <span style="color:#2F7DDE">The Phone Choice Puzzle</span>

Here is the list from the shop.

| Phone | Price (₹) | Storage (GB) | Battery (mAh) |
|:----:|:-----:|:-----:|:-----:|
| Nova 5 | 17,999 | 128 | 5,000 |
| Zip X | 21,499 | 256 | 5,500 |
| Leaf 3 | 14,999 | 64 | 6,000 |
| Orbit Pro | 19,499 | 256 | 4,500 |
| Pulse M | 18,499 | 128 | 6,000 |
| Kite 2 | 12,999 | 128 | 5,000 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Only phones under ₹20,000 with 128 GB or more stay.
- The remaining phones are in order of battery, largest first.
- Each phone shows its price per GB.

Here is how it might start. You do not need to understand it yet.

```python
import pandas as pd
ph = pd.DataFrame({"phone": ["Nova 5", "Kite 2"], "price": [17999, 12999], "gb": [128, 128]})
print(ph.assign(per_gb=ph["price"] / ph["gb"]))
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which phones are crossed out first?
> - Two phones tie on battery. How would you break the tie?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which phones meet both the budget and the storage rule?**
Hint: Check the price column, then the storage column.

**2. What is the price per GB of the Kite 2?**
Hint: Divide its price by its storage.

**3. Which phone would you choose, and why?**
Hint: Weigh battery life against price per GB.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do filtering, sorting and new columns work together to answer one question?**</span>
>
> And does the order of the steps change the answer?
