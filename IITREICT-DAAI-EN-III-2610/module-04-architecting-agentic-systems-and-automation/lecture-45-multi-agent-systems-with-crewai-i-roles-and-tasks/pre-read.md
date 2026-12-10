## <span style="color:#2F7DDE">Academic Session 45: Multi-Agent Systems with CrewAI I: Roles and Tasks</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 45: Multi-Agent Systems with CrewAI I: Roles and Tasks"]
  Q["<b>The Big Question</b><br/><i>Why give a job to a team of AI helpers with different roles?</i>"]
  CV["<b>Course use case</b><br/>An analyst, a writer and a reviewer plan one message to students"]
  RL["<b>Real-world example</b><br/>A housing society committee splitting Diwali fair jobs by role"]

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

Have you ever seen one person try to run a whole event alone?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> what a team of AI agents is.
- <span style="color:#D9660B">**Plan**</span> each agent's role, goal and task.
- <span style="color:#D9660B">**Differentiate**</span> a general helper from a specialist with a clear role.
- <span style="color:#D9660B">**Apply**</span> a small crew of agents to one goal.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> multi-agent systems, CrewAI agents, roles, goals, backstories, tasks, and crews.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

The Green Park society in Ludhiana holds a Diwali fair each year. Last year one volunteer did everything and forgot the lights. This year the committee gives each member one role. The treasurer tracks money, one member books stalls, and another checks the lights and safety.

A <span style="color:#D9660B">**multi-agent system**</span> means two or more AI agents, each with its own role, working towards one goal.

In your course, you will give AI agents roles and tasks and set them to work as a crew.

> <span style="color:#2F7DDE">**Think about it:**</span> What did one volunteer doing everything cost last year?

---

### <span style="color:#2F7DDE">The Fair Committee Puzzle</span>

Here is how the committee split the work.

| Role | Goal | Task this week |
|:----|:----|:----|
| Treasurer | Keep spending within ₹60,000 | List all costs so far |
| Stall manager | Fill 20 food stalls | Confirm stall bookings |
| Safety lead | No electrical faults | Test every light string |
| Coordinator | A fair that runs on time | Combine the three reports |

<span style="color:#D9660B">**What you want to happen:**</span>

- Give each member one clear role and goal.
- Give each role a task with a clear result.
- Combine the results into one plan.

Here is how it might start. You do not need to understand it yet.

```python
roles = {"Treasurer": "costs", "Stall manager": "bookings", "Safety lead": "lights"}
print(len(roles), list(roles.values()))
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What happens if two roles have the same task?
> - Who notices if the treasurer makes a mistake?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What number of roles report to the coordinator?**
Hint: Count the rows other than the coordinator.

**2. Which role would you add to check the other reports?**
Hint: Think of someone who reviews, not someone who does.

**3. What should each task's result look like?**
Hint: Think of a list, a count or a yes or no.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do you set roles and tasks so a team of AI agents beats a single agent?**</span>
>
> And when is one agent enough?
