## <span style="color:#2F7DDE">Academic Session 18: Functions: Reusable Building Blocks</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 18: Functions: Reusable Building Blocks"]
  Q["<b>The Big Question</b><br/><i>How can you write a set of steps once and reuse it with different inputs?</i>"]
  CV["<b>Course use case</b><br/>Analysts write one fare rule and reuse it for 120 bike-taxi rides"]
  RL["<b>Real-world example</b><br/>A family tea recipe scaled for any number of cups"]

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

Have you ever wondered how one tea recipe works for 2 cups and for 15?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the input and the result in Nani's tea recipe.
- <span style="color:#D9660B">**Explain**</span> why writing the recipe once saves work and mistakes.
- <span style="color:#D9660B">**Calculate**</span> the milk for 8 cups with the same recipe.
- <span style="color:#D9660B">**Examine**</span> what goes wrong when two copies of a recipe disagree.
- <span style="color:#D9660B">**Design**</span> a recipe card split into three small steps.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> def, parameters, calling a function, return, and splitting a task into functions.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Nani makes masala tea every evening. Her recipe is per cup: 100 ml water, 50 ml milk and one spoon of sugar. On a normal day she makes 3 cups. When the cousins visit, she makes 15. She never rewrites the recipe. She only changes the number of cups.

A <span style="color:#D9660B">**function**</span> means a named set of steps that takes an input and gives back a result.

In your course, you will write one fare rule as a function and reuse it for every ride.

> <span style="color:#2F7DDE">**Think about it:**</span> What is the one number Nani changes each time?

---

### <span style="color:#2F7DDE">The Tea Recipe Puzzle</span>

Here is how much tea Nani made this week.

| Day | Cups |
|:---:|:----:|
| Saturday | 3 |
| Sunday | 8 |
| Diwali evening | 15 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Write the recipe once.
- Get the water, milk and sugar for any number of cups.
- Change the milk amount in one place if Nani changes her recipe.

Here is how it might start. You do not need to understand it yet.

```python
def milk_needed(cups):
    return cups * 50
print(milk_needed(8))
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What number do you think this prints?
> - Where would you change the 50 if Nani adds more milk?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. How much milk does Nani need on Diwali evening?**
Hint: Multiply the cups by the milk for one cup.

**2. Nani writes the recipe on two cards and later edits only one. What happens?**
Hint: Think about which card her grandson picks up.

**3. Which three small steps make up one pot of tea?**
Hint: Think about measuring, boiling and serving.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can a program keep one copy of a rule and reuse it everywhere?**</span>
>
> And how does it hand back a result you can use in the next step?
