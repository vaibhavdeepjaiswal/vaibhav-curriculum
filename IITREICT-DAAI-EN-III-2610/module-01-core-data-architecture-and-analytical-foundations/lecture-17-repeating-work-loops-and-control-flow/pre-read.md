## <span style="color:#2F7DDE">Academic Session 17: Repeating Work: Loops and Control Flow</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 17: Repeating Work: Loops and Control Flow"]
  Q["<b>The Big Question</b><br/><i>How does a computer repeat one job for every item, and know when to skip or stop?</i>"]
  CV["<b>Course use case</b><br/>Analysts confirm 6 freed train seats from a waitlist of 10, skipping failed payments"]
  RL["<b>Real-world example</b><br/>A school bus collecting children stop by stop until its 12 seats are full"]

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

Have you ever wondered how a bus driver knows when to drive past a stop?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Name**</span> the 4 stops the bus visits, in route order.
- <span style="color:#D9660B">**Predict**</span> the empty seats left after each stop.
- <span style="color:#D9660B">**Determine**</span> the stop where all 12 seats fill up.
- <span style="color:#D9660B">**Differentiate**</span> a stop to drive past from a stop that ends the trip.
- <span style="color:#D9660B">**Plan**</span> the driver's rules for a route of any length.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> for loops, range(), while loops, break, continue, and if inside a loop.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Mr Joseph drives the morning school bus. His bus has 12 seats. At every stop he does the same job: open the door, let children in, count the seats left. If nobody is waiting, he drives past. Once the bus is full, he heads straight to school.

A <span style="color:#D9660B">**loop**</span> means a set of steps that repeats once for every item, or until a rule says stop.

In your course, you will use loops to go through rows of data one at a time.

> <span style="color:#2F7DDE">**Think about it:**</span> Would you write the same instruction 4 times, or once with "repeat"?

---

### <span style="color:#2F7DDE">The School Bus Puzzle</span>

Here is this morning's route, in order.

| Stop | Children waiting |
|:----:|:----------------:|
| Park Gate | 4 |
| Temple Road | 0 |
| Market | 6 |
| Lake View | 5 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Visit the stops in route order.
- Drive past any stop where nobody is waiting.
- Stop collecting the moment all 12 seats are full.

Here is how it might start. You do not need to understand it yet.

```python
for stop in ["Park Gate", "Temple Road", "Market"]:
    print("Bus reaches", stop)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What tells the bus that the list of stops has ended?
> - Where would a "drive past" rule fit in these lines?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What number of children can board at Lake View?**
Hint: Add the children from the first three stops, then take that from 12.

**2. Which stop does the bus drive past, and why?**
Hint: Look for a stop with nobody waiting.

**3. What happens to the children left at Lake View?**
Hint: Think about what a full bus must do next.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can one short set of steps run for every stop on a route?**</span>
>
> And how can it skip one stop, or end the whole trip early?
