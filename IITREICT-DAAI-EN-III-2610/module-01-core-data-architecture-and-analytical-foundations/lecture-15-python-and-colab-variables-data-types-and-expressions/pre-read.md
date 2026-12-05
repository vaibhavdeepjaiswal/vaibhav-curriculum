## <span style="color:#2F7DDE">Academic Session 15: Python and Colab: Variables, Data Types, and Expressions</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 15: Python and Colab: Variables, Data Types, and Expressions"]
  Q["<b>The Big Question</b><br/><i>How does a computer hold a price, a name and a yes-or-no answer, then do maths with them?</i>"]
  CV["<b>Course use case</b><br/>Analysts store one order's price, quantity and city, then check if the bill crosses ₹500"]
  RL["<b>Real-world example</b><br/>Buying snacks for a movie night at home on a ₹500 budget"]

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

Have you ever wondered how a shop's billing screen adds up your snacks and shows the change?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> which snack detail is a whole number, a decimal, a word or a yes-or-no answer.
- <span style="color:#D9660B">**Predict**</span> what goes wrong when Riya adds the text "150" to the number 310.
- <span style="color:#D9660B">**Use**</span> an online notebook to run a 3-line bill calculation.
- <span style="color:#D9660B">**Calculate**</span> the full snack bill of ₹310 from each price and quantity.
- <span style="color:#D9660B">**Check**</span> that the bill stays under ₹500 by printing each result.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Google Colab, variables, int, float, string, boolean, arithmetic and comparison operators, type conversion, print and type().
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Riya is hosting a movie night at home on Saturday. She has ₹500 for snacks. She writes each item, its price and the quantity to buy. Her brother texts "150" for his share of a pizza. Riya wants to know the total and whether she stays in budget.

A <span style="color:#D9660B">**variable**</span> means a labelled box that holds one value, such as a price.

In your course, you will store order details in the same way before checking any bill.

> <span style="color:#2F7DDE">**Think about it:**</span> Is the "150" in a text message a number or a word?

---

### <span style="color:#2F7DDE">The Movie Night Puzzle</span>

Here is Riya's snack list.

| Snack | Price (₹) | Quantity |
|:-----:|:---------:|:--------:|
| Popcorn | 45.50 | 2 |
| Cola | 40 | 3 |
| Nachos | 99 | 1 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Work out the cost of each snack.
- Add the three costs into one bill.
- Get a clear yes or no on the ₹500 budget.

Here is how it might start. You do not need to understand it yet.

```python
popcorn = 2 * 45.50
cola = 3 * 40
print(popcorn + cola)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why might the answer end in ".0"?
> - What would the computer do with the brother's "150"?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What does Riya spend on all three snacks?**
Hint: Multiply each price by its quantity, then add the three costs.

**2. Does the bill stay under ₹500, and by how much?**
Hint: Take the bill away from 500.

**3. Riya's brother sends "150". How would you add it to the bill?**
Hint: Think about how you would turn the text into a number first.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How does Python know that 45.50 is a price, but "150" is only text?**</span>
>
> And how can you check each answer before you trust it?
