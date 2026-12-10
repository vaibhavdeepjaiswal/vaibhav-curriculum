## <span style="color:#2F7DDE">MasterClass: The Agentic AI Frontier</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>MasterClass: The Agentic AI Frontier"]
  Q["<b>The Big Question</b><br/><i>What should an AI helper be allowed to do on its own?</i>"]
  CV["<b>Course use case</b><br/>Analysts design a refund agent with a human approval step"]
  RL["<b>Real-world example</b><br/>A school principal handing annual-day jobs to student helpers"]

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

Have you ever given someone a job and found they did it in the wrong order?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Compare**</span> the main tools people use to build AI agents.
- <span style="color:#D9660B">**Plan**</span> a goal as tasks with an order and a finish check.
- <span style="color:#D9660B">**Explain**</span> why long chains of steps go wrong more often.
- <span style="color:#D9660B">**Judge**</span> which actions need a person to approve them.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> agents, tools, memory, agent frameworks, task plans, compounding errors, and human approval.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Mr. Bhatt is principal of a school in Surat. The annual day is in three weeks. Student helpers will book the hall, print invitations, collect payments for costumes and send reminders to parents. Each helper can work alone. The principal must decide which jobs need a teacher's signature first.

An <span style="color:#D9660B">**AI agent**</span> means an AI program that chooses and carries out steps by itself to reach a goal.

In your course, you will design an agent that handles routine jobs alone and passes risky ones to a person.

> <span style="color:#2F7DDE">**Think about it:**</span> Should a helper spend school money without asking?

---

### <span style="color:#2F7DDE">The Annual Day Puzzle</span>

Here are the jobs and what each one waits for.

| Job | Waits for | Involves money? |
|:----|:----|:-----:|
| Book the hall | nothing | Yes |
| Print invitations | Book the hall | Yes |
| Send invitations | Print invitations | No |
| Collect costume fees | nothing | Yes |
| Send reminders | Send invitations | No |

<span style="color:#D9660B">**What you want to happen:**</span>

- Do every job after the jobs it waits for.
- Know when each job is finished.
- Send money jobs to a teacher before they happen.

Here is how it might start. You do not need to understand it yet.

```python
jobs = {"Book hall": True, "Print": True, "Send": False, "Fees": True, "Remind": False}
print([j for j, money in jobs.items() if money])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - If each helper gets a job right 9 times in 10, how often do all five go right?
> - What should happen when a helper is unsure?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. In what order would you do the five jobs?**
Hint: Start with the jobs that wait for nothing.

**2. How would you know that "Send invitations" is finished?**
Hint: Think of something you can count or tick off.

**3. Which jobs would you let a helper do without asking?**
Hint: Look at the money column.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do you give an AI agent freedom to work while keeping risky steps under control?**</span>
>
> And how do you know when its job is done?
