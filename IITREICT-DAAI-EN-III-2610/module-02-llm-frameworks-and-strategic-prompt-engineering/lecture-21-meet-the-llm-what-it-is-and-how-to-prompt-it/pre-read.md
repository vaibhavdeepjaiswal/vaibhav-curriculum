## <span style="color:#2F7DDE">Academic Session 21: Meet the LLM: What It Is and How to Prompt It</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 21: Meet the LLM: What It Is and How to Prompt It"]
  Q["<b>The Big Question</b><br/><i>How do you ask a chatbot so it answers the question you meant?</i>"]
  CV["<b>Course use case</b><br/>Analysts ask a chatbot which area has the slowest food deliveries"]
  RL["<b>Real-world example</b><br/>Asking a chatbot to plan a 3-day class trip to Jaipur"]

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

Have you ever asked a chatbot a question and got a long answer to a different question?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Describe**</span> what a chatbot does when it writes a reply.
- <span style="color:#D9660B">**Identify**</span> the missing details in a short trip question.
- <span style="color:#D9660B">**Write**</span> a trip question with a budget, a group size and a format.
- <span style="color:#D9660B">**Check**</span> one fact in a chatbot's trip plan against a trusted source.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> large language models, chat interfaces, prompts, context, output format, and checking answers.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Ms Kapoor is planning a 3-day class trip to Jaipur for 30 students. She types "Plan a Jaipur trip" into a chatbot. The reply suggests a luxury hotel, a hot-air balloon ride and a late-night food walk. None of it suits a school group on a ₹4,000 budget per student.

A <span style="color:#D9660B">**prompt**</span> means the message you type to tell a chatbot what you want.

In your course, you will write prompts that ask a chatbot clear questions about data.

> <span style="color:#2F7DDE">**Think about it:**</span> What did the chatbot not know about Ms Kapoor's trip?

---

### <span style="color:#2F7DDE">The Trip Prompt Puzzle</span>

Here are two prompts for the same trip.

| Part | Prompt A | Prompt B |
|:----:|:--------:|:--------:|
| Who it is for | not given | 30 students, age 14 |
| Budget | not given | ₹4,000 per student |
| Length | not given | 3 days, 2 nights |
| Reply format | not given | a day-by-day table |

<span style="color:#D9660B">**What you want to happen:**</span>

- The chatbot plans for the right group and budget.
- The reply comes back as a table you can print.
- You check ticket prices and timings before booking.

Here is how it might start. You do not need to understand it yet.

```python
group, budget = "30 students", 4000
print(f"Plan a 3-day Jaipur trip for {group}, Rs {budget} each.")
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which part of Prompt B changes the hotel choice the most?
> - Why might the chatbot still get a ticket price wrong?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What is the total budget for the whole class?**
Hint: Multiply the students by the budget per student.

**2. Which detail would you add to Prompt B for a rainy week?**
Hint: Think about what the class can do indoors.

**3. How would you check the entry fee the chatbot gives for Amber Fort?**
Hint: Think about who sets the fee.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**What makes a prompt clear enough that the reply answers your real question?**</span>
>
> And which parts of a reply should you always check yourself?
