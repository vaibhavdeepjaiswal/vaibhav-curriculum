## <span style="color:#2F7DDE">Academic Session 32: Selecting Data: loc and iloc</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 32: Selecting Data: loc and iloc"]
  Q["<b>The Big Question</b><br/><i>Do you find a row by its name or by its place in line?</i>"]
  CV["<b>Course use case</b><br/>Analysts pull exact rows and columns from a large table"]
  RL["<b>Real-world example</b><br/>A guard finding a car in an apartment parking lot"]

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

Have you ever been told "Slot 14" and found it was not the 14th slot?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Differentiate**</span> a slot's label from its place in the row.
- <span style="color:#D9660B">**Identify**</span> the car parked in a named slot.
- <span style="color:#D9660B">**Determine**</span> which slot sits third in the row.
- <span style="color:#D9660B">**Apply**</span> a rule such as "electric cars only" to find matching slots.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> label-based selection with loc, position-based selection with iloc, boolean filters, and slicing rows and columns.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Joseph is the night guard at an apartment complex in Kochi. Each parking slot has a painted number, but slots 13 and 15 were removed to widen a ramp. A visitor asks for slot 14. The guard counts 14 places along the row and reaches slot 16. Slot 14 is one place earlier.

A <span style="color:#D9660B">**label**</span> means the name painted on a slot, which stays the same even when other slots are removed.

In your course, you will select table rows by label or by position.

> <span style="color:#2F7DDE">**Think about it:**</span> Why does a removed slot change the count but not the labels?

---

### <span style="color:#2F7DDE">The Parking Row Puzzle</span>

Here is one row of the parking lot.

| Place in row | Slot label | Car | Electric? |
|:----:|:-----:|:-----:|:-----:|
| 1st | 11 | Swift | No |
| 2nd | 12 | Nexon EV | Yes |
| 3rd | 14 | Creta | No |
| 4th | 16 | Tiago EV | Yes |

<span style="color:#D9660B">**What you want to happen:**</span>

- "Slot 14" takes you to the Creta.
- "The 3rd place" also takes you to the Creta.
- "Electric cars" gives you slots 12 and 16.

Here is how it might start. You do not need to understand it yet.

```python
import pandas as pd
lot = pd.DataFrame({"car": ["Swift", "Nexon EV", "Creta", "Tiago EV"]}, index=[11, 12, 14, 16])
print(lot.loc[14, "car"], lot.iloc[3, 0])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why do the two lookups give different cars?
> - Which car is at position 0?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which car is in slot 16, and at which place in the row?**
Hint: Read the label column, then the place column.

**2. If slot 12 is removed, what changes for slot 14?**
Hint: One of its two descriptions changes and one stays.

**3. How would you list every electric car in the row?**
Hint: Check the last column one slot at a time.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When should you select rows by label, and when by position?**</span>
>
> And how do you pick only the rows that match a rule?
