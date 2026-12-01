## <span style="color:#2F7DDE">Academic Session 14: Advanced Problem Solving with SQL</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 14: Advanced Problem Solving with SQL"]
  Q["<b>The Big Question</b><br/><i>How do you compare two lists and sort each name into a group?</i>"]
  CV["<b>Course use case</b><br/>Analysts find which of 24 October gym members stopped coming in November, then pick an offer for each"]
  RL["<b>Real-world example</b><br/>Two friends merging their guest lists for a joint birthday party"]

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

Have you ever wondered how two hosts send one invite to a friend they both invited?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the guests who appear on both Isha's list and Dev's list.
- <span style="color:#D9660B">**Classify**</span> each of the 4 guests into a return gift group by age.
- <span style="color:#D9660B">**Determine**</span> the full party list, with no name written twice.
- <span style="color:#D9660B">**Compare**</span> the two lists to find the guest only Isha invited.
- <span style="color:#D9660B">**Plan**</span> the steps from two raw lists to a final count of each gift.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> CASE WHEN, UNION, INTERSECT, EXCEPT, and one workflow with filters, groups, joins and windows.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Isha and Dev are throwing a joint birthday party. Each of them writes a guest list on their own. Two friends appear on both lists. Nobody wants to send the same friend two invites. They also want a return gift that suits each guest's age.

A <span style="color:#D9660B">**set operation**</span> means a way to join, match or subtract two lists of names.

In your course, you will use the same moves to find gym members who stopped coming.

> <span style="color:#2F7DDE">**Think about it:**</span> How would you spot a name that sits on both lists?

---

### <span style="color:#2F7DDE">The Party List Puzzle</span>

Here are the two guest lists, side by side.

| List owner | Guest | Age |
|:----------:|:-----:|:---:|
| Isha | Kiran | 9 |
| Isha | Mira | 11 |
| Isha | Sahil | 12 |
| Dev | Kiran | 9 |
| Dev | Omar | 8 |
| Dev | Sahil | 12 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Send exactly one invite to each guest.
- Give a colouring kit to guests under 10 and a puzzle book to the rest.
- Work out the number of each gift to buy.

Here is how it might start. You do not need to understand it yet.

```sql
SELECT guest FROM isha_list
INTERSECT
SELECT guest FROM dev_list;
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which names do you think this returns?
> - What word could ask for the names on Isha's list only?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What is the count of different guests at the party?**
Hint: Cross out a name the second time you see it.

**2. What number of colouring kits and puzzle books do the hosts need?**
Hint: Check each guest's age against 10, once per guest.

**3. Which guest did Isha invite but Dev did not?**
Hint: Take Isha's names and remove any that Dev also wrote.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can a query join, match or subtract two lists of names?**</span>
>
> And how can it give each name a label, such as a gift, by a rule?
