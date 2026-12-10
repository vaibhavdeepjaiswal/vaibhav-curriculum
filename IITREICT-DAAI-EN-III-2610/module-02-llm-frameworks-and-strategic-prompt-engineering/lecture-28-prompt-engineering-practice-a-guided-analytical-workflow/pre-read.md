## <span style="color:#2F7DDE">Academic Session 28: Prompt Engineering Practice: A Guided Analytical Workflow</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 28: Prompt Engineering Practice: A Guided Analytical Workflow"]
  Q["<b>The Big Question</b><br/><i>How do you go from a loose question to a checked answer in one sitting?</i>"]
  CV["<b>Course use case</b><br/>Analysts move from a manager's question to an LLM-assisted, verified insight"]
  RL["<b>Real-world example</b><br/>A school magazine team deciding which canteen dish to feature"]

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

Have you ever started a school project with a fuzzy question and ended with a clear answer?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the exact question hidden in a loose request.
- <span style="color:#D9660B">**Plan**</span> the 4 stages from survey to magazine article.
- <span style="color:#D9660B">**Calculate**</span> each dish's share of votes from a tally.
- <span style="color:#D9660B">**Check**</span> the article's claims against the tally before printing.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> combining prompt techniques, end-to-end workflows, verification at each step, and writing insights.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Tanya edits the school magazine. The principal says, "Find out what students think of the canteen." That request is loose. Tanya's team turns it into one question: which dish do students want kept on the menu? They run a vote, count it, write the article, and check every number before printing.

A <span style="color:#D9660B">**workflow**</span> means a fixed series of steps that takes a task from start to finish.

In your course, you will run a full workflow from question to checked insight with an LLM's help.

> <span style="color:#2F7DDE">**Think about it:**</span> What would go wrong if the team skipped the checking step?

---

### <span style="color:#2F7DDE">The Canteen Vote Puzzle</span>

Here is the tally from 200 student votes.

| Dish | Votes |
|:----:|:-----:|
| Veg pulao | 74 |
| Idli sambar | 58 |
| Rajma chawal | 46 |
| Pasta | 22 |

<span style="color:#D9660B">**What you want to happen:**</span>

- The article answers the one exact question.
- Every percentage in the article matches the tally.
- The article ends with a clear suggestion for the canteen.

Here is how it might start. You do not need to understand it yet.

```python
votes = {"Veg pulao": 74, "Idli sambar": 58, "Rajma chawal": 46, "Pasta": 22}
print(round(votes["Veg pulao"] / sum(votes.values()) * 100), "%")
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What share of the votes did pasta get?
> - Which claim in an article would you check first?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What share of the votes went to the top two dishes together?**
Hint: Add their votes, then divide by 200.

**2. Which loose words in the principal's request needed pinning down?**
Hint: Look for a word with two or more possible meanings.

**3. What would you suggest to the canteen from this tally?**
Hint: Think about the dish with the fewest votes.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do you combine prompting and checking to turn a question into a trusted insight?**</span>
>
> And where in the workflow should each check happen?
