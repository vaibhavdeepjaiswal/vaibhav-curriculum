## <span style="color:#2F7DDE">Academic Session 40: Exploratory Data Analysis: An End-to-End Practice</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 40: Exploratory Data Analysis: An End-to-End Practice"]
  Q["<b>The Big Question</b><br/><i>How do you go from a raw file to findings you can trust?</i>"]
  CV["<b>Course use case</b><br/>Analysts explore used-car listings to see what drives price"]
  RL["<b>Real-world example</b><br/>A new joiner comparing flat rents before moving city"]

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

Have you ever trusted an average that one strange value had pulled off course?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Plan**</span> the steps of an exploration from raw file to summary.
- <span style="color:#D9660B">**Identify**</span> values that look wrong before you analyse them.
- <span style="color:#D9660B">**Compare**</span> groups fairly by holding other factors fixed.
- <span style="color:#D9660B">**Explain**</span> your findings and open questions in a short story.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> inspecting, cleaning, odd values, fair comparisons, open questions, and data stories.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Arjun has a new job in Bhopal and needs a flat. A friend sends a list of rent listings copied from three websites. Rents are written as "₹12k", "12000" and "12,000/month". One listing says ₹1,10,000 for a 1BHK. Arjun wants to know what a fair rent is in each area.

<span style="color:#D9660B">**Exploratory data analysis**</span> means looking at data step by step to learn what it says before deciding anything.

In your course, you will explore a full dataset in one sitting, from raw file to short story.

> <span style="color:#2F7DDE">**Think about it:**</span> Is the ₹1,10,000 flat a palace or a typo?

---

### <span style="color:#2F7DDE">The Rent List Puzzle</span>

Here are six listings after Arjun turns every rent into rupees.

| Area | Type | Rent (₹) |
|:----:|:----:|:-----:|
| Arera Colony | 1BHK | 11,000 |
| Arera Colony | 2BHK | 18,000 |
| MP Nagar | 1BHK | 1,10,000 |
| MP Nagar | 1BHK | 10,500 |
| Kolar Road | 2BHK | 13,000 |
| Kolar Road | 1BHK | 8,000 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Put every rent in one number format.
- Spot the listing that does not fit.
- Compare areas using flats of the same type.

Here is how it might start. You do not need to understand it yet.

```python
rents = [11000, 18000, 110000, 10500, 13000, 8000]
print(sum(rents) / len(rents), sorted(rents)[2:4])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why does the average land far above most rents?
> - Is Arera Colony dearer, or does it have bigger flats?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What is the average rent with the ₹1,10,000 listing removed?**
Hint: Add the other five rents and divide by five.

**2. How would you check whether ₹1,10,000 is a typo?**
Hint: Compare it with other 1BHK flats in the same area.

**3. Which two flats would you compare to judge Arera Colony against Kolar Road?**
Hint: Pick flats of the same type.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**In what order should you inspect, clean, chart and compare data?**</span>
>
> And how do you tell a real pattern from a mix-up of groups?
