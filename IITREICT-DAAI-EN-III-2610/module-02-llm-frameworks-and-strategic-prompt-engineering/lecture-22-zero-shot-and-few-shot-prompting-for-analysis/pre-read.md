## <span style="color:#2F7DDE">Academic Session 22: Zero-Shot and Few-Shot Prompting for Analysis</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 22: Zero-Shot and Few-Shot Prompting for Analysis"]
  Q["<b>The Big Question</b><br/><i>When does showing a few examples beat explaining the rule?</i>"]
  CV["<b>Course use case</b><br/>Analysts sort 120 customer messages into 4 teams using a chatbot"]
  RL["<b>Real-world example</b><br/>Teaching a new library helper to shelve books by showing 3 sorted ones"]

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

Have you ever learned a new task faster by seeing one done than by hearing the rules?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Name**</span> the 4 shelf codes in the school library.
- <span style="color:#D9660B">**Explain**</span> why a sorted example teaches a rule that words leave unclear.
- <span style="color:#D9660B">**Classify**</span> 3 new books using the sorted examples.
- <span style="color:#D9660B">**Compare**</span> shelving with rules only against shelving with examples.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> zero-shot prompting, few-shot prompting, examples in a prompt, classification, and extraction.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Mr Fernandes runs the school library. A new student helper, Diya, must shelve returned books. He tells her to sort them into FIC, SCI, HIS and REF. Diya puts a book about the history of science on the wrong shelf. Then he shows her 3 books already shelved, and she gets the next 10 right.

<span style="color:#D9660B">**Few-shot**</span> means teaching by giving a few solved examples before the new task.

In your course, you will give a chatbot solved examples so it labels data your way.

> <span style="color:#2F7DDE">**Think about it:**</span> What did the 3 shelved books show Diya that the codes alone did not?

---

### <span style="color:#2F7DDE">The Library Shelf Puzzle</span>

Here are 3 books Mr Fernandes has already shelved.

| Book title | Shelf code |
|:----------:|:----------:|
| A Short History of Rockets | SCI |
| Oxford Junior Dictionary | REF |
| The Mughal Empire for Kids | HIS |

<span style="color:#D9660B">**What you want to happen:**</span>

- Diya uses only the 4 shelf codes, written the same way every time.
- A science-history book goes to SCI, as in the example.
- Diya asks for help when a book fits no shelf.

Here is how it might start. You do not need to understand it yet.

```python
shelved = {"A Short History of Rockets": "SCI"}
print(shelved["A Short History of Rockets"])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which shelf would "History of Medicine" go to after the examples?
> - What would happen if all 3 examples came from the same shelf?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which shelf would "Atlas of India" go to?**
Hint: Look at the type of book a dictionary is.

**2. Why did the rockets example matter more than the dictionary example?**
Hint: Think about which book could fit two shelves.

**3. When would the codes alone be enough for Diya?**
Hint: Think about a book that clearly fits one shelf.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do a few solved examples steer a chatbot towards your own labels?**</span>
>
> And when is a plain instruction enough?
