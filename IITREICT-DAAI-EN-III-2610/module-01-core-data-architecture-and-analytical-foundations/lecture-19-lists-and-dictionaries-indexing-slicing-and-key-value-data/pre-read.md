## <span style="color:#2F7DDE">Academic Session 19: Lists and Dictionaries: Indexing, Slicing, and Key-Value Data</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 19: Lists and Dictionaries: Indexing, Slicing, and Key-Value Data"]
  Q["<b>The Big Question</b><br/><i>How do you point to one item in a row, a grid or a lookup table?</i>"]
  CV["<b>Course use case</b><br/>Analysts mark seat C5 in a 5-row cinema seat map without booking the wrong seat"]
  RL["<b>Real-world example</b><br/>Finding your third period on the school timetable, and who teaches it"]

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

Have you ever wondered how you find one class on a timetable full of boxes?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the first and the last period of Monday.
- <span style="color:#D9660B">**Explain**</span> why a timetable grid works like any table of data.
- <span style="color:#D9660B">**Determine**</span> Tuesday's third period from its row and column.
- <span style="color:#D9660B">**Use**</span> a subject-to-teacher list to find who teaches Science.
- <span style="color:#D9660B">**Compare**</span> the first two periods of Monday and Wednesday.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> lists, indexing, slicing, 2D lists, and dictionaries.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Meher keeps her class timetable on her phone. Each day is a row of four periods. To check Tuesday's third period, she finds the Tuesday row, then counts across. A second list beside it says which teacher takes each subject. She looks up a subject and reads the teacher's name.

An <span style="color:#D9660B">**index**</span> means the position number of an item in an ordered list.

In your course, you will point to rows and columns of real data tables in exactly this way.

> <span style="color:#2F7DDE">**Think about it:**</span> Do you count the first period as 1, or as 0?

---

### <span style="color:#2F7DDE">The Timetable Puzzle</span>

Here is Meher's timetable for three days.

| Day | Period 1 | Period 2 | Period 3 | Period 4 |
|:---:|:--------:|:--------:|:--------:|:--------:|
| Monday | Maths | English | Science | Hindi |
| Tuesday | Science | Maths | Art | English |
| Wednesday | Hindi | Science | Maths | PE |

Teachers: Maths is Mrs Rao, Science is Mr Khan, English is Ms D'Souza, and Hindi is Mr Verma.

<span style="color:#D9660B">**What you want to happen:**</span>

- Point to one period by its day and its position.
- Pick out the first two periods of any day.
- Look up a teacher from a subject's name.

Here is how it might start. You do not need to understand it yet.

```python
monday = ["Maths", "English", "Science", "Hindi"]
print(monday[0])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which subject do you think this prints?
> - Why might a computer start counting from 0?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What is Wednesday's third period, and who teaches it?**
Hint: Find the row, count across, then check the teacher list.

**2. Which subjects fill the first two periods on Monday, and on Wednesday?**
Hint: Cover periods 3 and 4 with your hand.

**3. Meher needs Mr Khan on Wednesday. Which period should she go to?**
Hint: Find his subject first, then look along Wednesday's row.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can a program point to one box in a row, or in a grid of rows?**</span>
>
> And how can it look up a value by a name, not by a position?
