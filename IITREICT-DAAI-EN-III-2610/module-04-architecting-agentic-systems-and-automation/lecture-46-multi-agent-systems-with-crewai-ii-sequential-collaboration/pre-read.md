## <span style="color:#2F7DDE">Academic Session 46: Multi-Agent Systems with CrewAI II: Sequential Collaboration</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 46: Multi-Agent Systems with CrewAI II: Sequential Collaboration"]
  Q["<b>The Big Question</b><br/><i>How does work pass cleanly from one AI agent to the next?</i>"]
  CV["<b>Course use case</b><br/>A crew that turns ride data into a checked report for a city manager"]
  RL["<b>Real-world example</b><br/>A school magazine article moving from writer to editor to proofreader"]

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

Have you ever passed on a message that changed by the time it reached the end?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Plan**</span> the order in which agents take turns on a task.
- <span style="color:#D9660B">**Explain**</span> how one agent's result reaches the next agent.
- <span style="color:#D9660B">**Identify**</span> where a fact changed as work passed along.
- <span style="color:#D9660B">**Apply**</span> a crew of agents to an analysis task.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> sequential crews, task context, hand-offs, crew logs, and analytical crews.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

A school in Shillong prints a magazine each term. A student writes a report on the sports day. The editor shortens it, and the proofreader checks spelling. In the printed copy, the relay team's time reads 58 seconds instead of 52. Nobody knows which hand-off changed it.

A <span style="color:#D9660B">**hand-off**</span> means one worker passing their finished result to the next worker.

In your course, you will build a crew where each agent's result feeds the next one.

> <span style="color:#2F7DDE">**Think about it:**</span> How would the school find where 52 became 58?

---

### <span style="color:#2F7DDE">The Magazine Puzzle</span>

Here is the relay time at each stage of the article.

| Stage | Who | Relay time written |
|:----|:----|:-----:|
| Score sheet | Sports teacher | 52 s |
| First draft | Student writer | 52 s |
| Edited draft | Editor | 58 s |
| Proofread copy | Proofreader | 58 s |

<span style="color:#D9660B">**What you want to happen:**</span>

- Pass each result to the next person in order.
- Keep a copy of every stage.
- Check the final facts against the score sheet.

Here is how it might start. You do not need to understand it yet.

```python
stages = {"sheet": 52, "draft": 52, "edited": 58, "proofread": 58}
print([s for s, t in stages.items() if t != stages["sheet"]])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why did the proofreader not catch the change?
> - What if each person could see the score sheet too?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. At which stage did the time first change?**
Hint: Compare each row with the score sheet.

**2. What did the proofreader check, and what did they not check?**
Hint: Think about spelling versus facts.

**3. What one change to the process would stop this?**
Hint: Think about who sees the original numbers.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do you pass work between AI agents without losing or changing the facts?**</span>
>
> And how do you see what each agent added?
