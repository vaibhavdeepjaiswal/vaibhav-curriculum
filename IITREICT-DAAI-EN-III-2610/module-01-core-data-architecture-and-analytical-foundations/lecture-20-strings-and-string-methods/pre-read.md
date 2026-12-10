## <span style="color:#2F7DDE">Academic Session 20: Strings and String Methods</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 20: Strings and String Methods"]
  Q["<b>The Big Question</b><br/><i>How do you tidy, cut and join text that people typed in a hurry?</i>"]
  CV["<b>Course use case</b><br/>Analysts pull the 6-digit PIN code out of 120 messy delivery addresses"]
  RL["<b>Real-world example</b><br/>Printing neat name badges for a school science fair from a sign-up form"]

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

Have you ever wondered how a badge printer turns "  aarav MEHTA " into "Aarav Mehta"?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the extra spaces and wrong capitals in 4 typed names.
- <span style="color:#D9660B">**Describe**</span> how a badge line is built from a first and a last name.
- <span style="color:#D9660B">**Apply**</span> one tidy-up rule so every name prints the same way.
- <span style="color:#D9660B">**Determine**</span> the 3-letter table code "AAR" from the name Aarav.
- <span style="color:#D9660B">**Judge**</span> whether a cleaned name is ready to print.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> strings, joining strings, indexing, slicing, and string methods such as strip, title, replace and split.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Ms Iyer is printing name badges for the school science fair. Forty students filled in a sign-up form. Priya typed in capitals, Aarav in small letters, and Kabir added spaces. One wrote only a first name. She wants every badge to look the same, with a short table code under the name.

A <span style="color:#D9660B">**string**</span> means a piece of text, such as a name, stored as a row of characters.

In your course, you will clean names, addresses and codes in data the same way.

> <span style="color:#2F7DDE">**Think about it:**</span> Is " Kabir" with a space the same name as "Kabir" to a computer?

---

### <span style="color:#2F7DDE">The Name Badge Puzzle</span>

Here is what four students typed.

| Typed on the form | Wanted on the badge | Table code |
|:-----------------:|:-------------------:|:----------:|
| "  aarav mehta " | Aarav Mehta | AAR |
| "PRIYA nair" | Priya Nair | PRI |
| "kabir  " | Kabir | KAB |
| "meera   joshi" | Meera Joshi | MEE |

<span style="color:#D9660B">**What you want to happen:**</span>

- Remove the extra spaces at both ends and in the middle.
- Start each word with one capital letter.
- Make a table code from the first 3 letters, in capitals.

Here is how it might start. You do not need to understand it yet.

```python
typed = "  aarav mehta "
print(typed.strip().title())
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What do you think each word after the dot does?
> - What would still be wrong with "meera   joshi"?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What is Priya's badge line and table code?**
Hint: Fix the capitals first, then take the first 3 letters.

**2. Why might "kabir  " print a badge that looks off-centre?**
Hint: Look at what comes after the last letter.

**3. How would you fix the gap inside "meera   joshi"?**
Hint: Think about splitting the name into words, then joining them again.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can a program tidy, cut and join text in a few short steps?**</span>
>
> And how can it find one piece, such as a code, inside a long line?
