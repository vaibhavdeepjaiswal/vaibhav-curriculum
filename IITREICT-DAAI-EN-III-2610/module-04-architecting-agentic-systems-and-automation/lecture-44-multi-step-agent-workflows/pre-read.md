## <span style="color:#2F7DDE">Academic Session 44: Multi-Step Agent Workflows</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 44: Multi-Step Agent Workflows"]
  Q["<b>The Big Question</b><br/><i>How do you split a goal into steps and find the step that fails?</i>"]
  CV["<b>Course use case</b><br/>A service desk workflow that reads a complaint, checks warranty and replies"]
  RL["<b>Real-world example</b><br/>Renewing a passport, one checked step at a time"]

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

Have you ever had a form rejected and not known which part was wrong?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Plan**</span> a workflow as a chain of small steps.
- <span style="color:#D9660B">**Differentiate**</span> steps that need AI judgement from steps plain code can do.
- <span style="color:#D9660B">**Apply**</span> a chain where each step uses the last step's result.
- <span style="color:#D9660B">**Identify**</span> the failing step from a record of each run.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> workflow design, steps and state, LangGraph, chaining, step logs, testing and debugging.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Mrs. Kulkarni in Nashik needs to renew a passport. The steps are: fill the form, upload a photo, book a slot, visit the office. The upload is rejected twice. Mrs. Kulkarni checks each step's message and finds the photo is too dark. Only the photo is retaken; the other steps stay as they were.

A <span style="color:#D9660B">**workflow**</span> means a fixed series of steps where each step passes its result to the next.

In your course, you will build a service desk workflow and fix the step that fails.

> <span style="color:#2F7DDE">**Think about it:**</span> Why was the whole form not filled again?

---

### <span style="color:#2F7DDE">The Passport Puzzle</span>

Here is Mrs. Kulkarni's record of each step.

| Step | Needs | Result |
|:----|:----|:-----:|
| Fill form | Old passport details | Done |
| Upload photo | Form number | Rejected |
| Upload photo again | Form number | Rejected |
| Upload brighter photo | Form number | Done |
| Book slot | Photo accepted | Done |

<span style="color:#D9660B">**What you want to happen:**</span>

- Do each step only after the step it needs.
- Keep a note of each step's result.
- Fix only the step that failed.

Here is how it might start. You do not need to understand it yet.

```python
log = ["form: done", "photo: rejected", "photo: rejected", "photo: done", "slot: done"]
print([s for s in log if "rejected" in s])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What if the slot step started before the photo was accepted?
> - Would a single "application failed" message have helped?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What number of attempts did the photo step take?**
Hint: Count the photo rows.

**2. Which step depends on the photo step?**
Hint: Look at the "Needs" column.

**3. What note would have helped fix the photo on the first try?**
Hint: Think of what the rejection message could say.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do you design steps so that a failure points straight to its cause?**</span>
>
> And which steps should an AI do, and which should plain code do?
