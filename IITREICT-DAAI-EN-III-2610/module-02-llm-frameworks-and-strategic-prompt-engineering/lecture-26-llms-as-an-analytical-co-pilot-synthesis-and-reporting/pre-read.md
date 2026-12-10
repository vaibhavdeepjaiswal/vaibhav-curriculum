## <span style="color:#2F7DDE">Academic Session 26: LLMs as an Analytical Co-Pilot: Synthesis and Reporting</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 26: LLMs as an Analytical Co-Pilot: Synthesis and Reporting"]
  Q["<b>The Big Question</b><br/><i>How do you turn a table of results into a short report you can trust?</i>"]
  CV["<b>Course use case</b><br/>Analysts ask an LLM to draft a summary of monthly results, then check every number"]
  RL["<b>Real-world example</b><br/>A house captain writing the sports day report for the principal"]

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

Have you ever had to explain a full results sheet to someone with 2 minutes to spare?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Recall**</span> the points each house scored on sports day.
- <span style="color:#D9660B">**Summarise**</span> the day's results in 3 sentences.
- <span style="color:#D9660B">**Check**</span> every number in a drafted report against the score sheet.
- <span style="color:#D9660B">**Design**</span> a short report the principal can read in 1 minute.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> synthesis, drafting reports, verifying AI output, and stakeholder-ready summaries.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Meera is captain of Blue House. After sports day, the principal asks her for a short report by evening. Meera's friend drafts it quickly with a chatbot. The draft reads well, but it says Blue House won the relay. Green House won the relay.

A <span style="color:#D9660B">**stakeholder**</span> means a person who will use your report to make a decision.

In your course, you will draft reports with an LLM and check each number before sending.

> <span style="color:#2F7DDE">**Think about it:**</span> Why might a smooth, confident draft still hold a wrong fact?

---

### <span style="color:#2F7DDE">The Sports Day Puzzle</span>

Here is the final score sheet.

| House | Track points | Field points | Relay winner |
|:-----:|:------------:|:------------:|:------------:|
| Blue | 48 | 30 | No |
| Green | 41 | 35 | Yes |
| Red | 39 | 28 | No |

<span style="color:#D9660B">**What you want to happen:**</span>

- The report names the overall winner with the right total.
- Every number in the report matches the score sheet.
- The principal can read it in 1 minute.

Here is how it might start. You do not need to understand it yet.

```python
totals = {"Blue": 48 + 30, "Green": 41 + 35, "Red": 39 + 28}
print(max(totals, key=totals.get), totals)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which house wins overall once you add the points?
> - Which line of the draft would you check first?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. By what number of points does the winning house lead?**
Hint: Subtract the second total from the first.

**2. How would you catch the wrong relay claim before sending?**
Hint: Put each claim in the draft next to the score sheet.

**3. What should a 3-sentence report leave out?**
Hint: Think about what the principal will decide using it.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do you use an LLM to draft a summary without passing on its mistakes?**</span>
>
> And what makes a summary ready for a busy reader?
