## <span style="color:#2F7DDE">Academic Session 47: Responsible and Reliable Agents: Guardrails and Verification</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 47: Responsible and Reliable Agents: Guardrails and Verification"]
  Q["<b>The Big Question</b><br/><i>What should stop an AI agent before it says or does the wrong thing?</i>"]
  CV["<b>Course use case</b><br/>An insurance claim assistant with privacy filters, reply checks and human review"]
  RL["<b>Real-world example</b><br/>A new bank clerk who must get a manager's signature for large withdrawals"]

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

Have you ever needed a manager's signature for something you could do yourself?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Apply**</span> rules that check an AI agent's input and output.
- <span style="color:#D9660B">**Plan**</span> where a person reviews the agent's work.
- <span style="color:#D9660B">**Judge**</span> which personal data an agent should never see.
- <span style="color:#D9660B">**Identify**</span> mistakes that slip past the rules.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> guardrails, data redaction, output checks, human review, privacy, and the limits of automation.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Pooja joins a bank branch in Agra as a clerk. On day one, Pooja gets three rules. A clerk may pay out up to ₹50,000 alone. Anything larger needs the manager's signature. A clerk must never read a customer's account number aloud at the counter.

A <span style="color:#D9660B">**guardrail**</span> means a fixed rule that blocks or redirects an AI agent's unsafe action.

In your course, you will add privacy filters, reply checks and human review to a claim assistant.

> <span style="color:#2F7DDE">**Think about it:**</span> Why does the bank not trust a new clerk with every payment?

---

### <span style="color:#2F7DDE">The Bank Counter Puzzle</span>

Here are the requests at Pooja's counter one morning.

| Customer request | Amount (₹) | Rule that applies | Who decides |
|:----|:-----:|:----|:----|
| Cash withdrawal | 20,000 | Under ₹50,000 | Clerk |
| Cash withdrawal | 1,20,000 | Over ₹50,000 | Manager |
| Change of address | 0 | Needs ID check | Clerk, with ID |
| Close a loan early | 3,00,000 | Needs approval | Manager |

<span style="color:#D9660B">**What you want to happen:**</span>

- Let routine requests through quickly.
- Send risky ones to the manager.
- Keep private details out of sight.

Here is how it might start. You do not need to understand it yet.

```python
requests = [20000, 120000, 0, 300000]
print(["manager" if a > 50000 else "clerk" for a in requests])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What if a customer splits ₹1,20,000 into three withdrawals?
> - Which requests should never be left to the clerk alone?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which requests go to the manager?**
Hint: Compare each amount with ₹50,000.

**2. What could slip past the ₹50,000 rule?**
Hint: Think about the same customer coming back.

**3. Which details should the clerk not read aloud?**
Hint: Think about what a stranger in the queue could use.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which rules let an AI agent help quickly but never act beyond its limits?**</span>
>
> And what should stay with a person no matter how capable the agent becomes?
