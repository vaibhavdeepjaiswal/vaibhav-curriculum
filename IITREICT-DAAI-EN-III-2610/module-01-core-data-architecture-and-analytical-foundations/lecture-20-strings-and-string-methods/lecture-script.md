# <font color='#1d4ed8'>Lecture Script: Strings and String Methods</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Read a tracking ID character by character, and build labels | Create, combine, and index into strings | 24 |
| 2 | Tidy names, phones and addresses with string methods | Use common string methods for cleaning and formatting | 34 |
| 3 | Cut the hub code and the PIN out of longer text | Slice strings to extract parts | 24 |
| 4 | Pull the right PIN out of 4 messy addresses | Apply string operations to messy text data | 26 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Topic 2 is the longest because it has the most new methods. Let learners guess each output before you run it. Topic 4 holds the bug from the Problem Statement.
> All outputs below come from a real Python 3 run. For an error, the script shows only the last line of the traceback.

---

## <font color='blue'>Scenario</font>

It is a Monday at a Delhivery-style courier company. Let's call it ShipFast. Every parcel arrives at a sorting centre with a tracking ID, a phone number and an address typed by the sender. The sorting code reads the 6-digit **PIN code** from the address and sends the parcel to a hub by its first 3 digits:

| PIN starts with | Hub |
|:-:|:--|
| 560 | Bengaluru |
| 400 | Mumbai |
| 110 | Delhi |
| 411 | Pune |
| anything else | the manual sorting desk |

Four of today's parcels:

| tracking_id | customer | phone | address |
|:--|:--|:--|:--|
| DLV-2026-BLR-004521 | Aditi | 98450 12345 | 12 MG Road, Koramangala, Bengaluru 560034 |
| DLV-2026-BOM-004522 | Faisal | +91-9820012345 | Flat 3B, Lake Towers, Powai, Mumbai 400076␣ |
| DLV-2026-DEL-004523 | Gauri | 09810012345 | B-104 Green Park, New Delhi, PIN 110016. |
| DLV-2026-PNQ-004524 | Harsh | 9822012345 | 56 Ring Road, Pune 411038, near Metro |

> <font color="red">**🎯 Instructor Note**</font> Delhivery is only the setting. Don't say it uses this code or this data. The 120 parcels in `data/courier_parcels.csv` are invented for teaching. The ␣ marks a trailing space that is invisible on screen.

---

## <font color='blue'>Problem Statement</font>

The first sorting code took the PIN as "the last 6 characters of the address". It worked on Aditi's address. It ran without any error on all 120 parcels that day.

But 48 parcels went to the manual sorting desk, because their "PIN" came out as text such as "00076 " or " Metro". One parcel was worse. Isha's address ended "Pune 411014." with a full stop, so the code read "11014.", which starts with 110. Her parcel was sent to Delhi.

> <font color='purple'>**How do we pull exactly the right piece of text out of a messy line, however the sender typed it?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Faisal's address ends 'Mumbai 400076 ' with one space at the end. What is its last 6 characters?" Options: "400076", "00076 ", "Mumbai", "400076 ". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Last session, lists had positions and slices. A string works the same way, one character per position. Each tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | quotes, `+`, `*`, `len()`, `s[i]` | text is a row of characters you can count, join and index |
| 2 | `.strip()`, `.title()`, `.upper()`, `.lower()`, `.replace()`, `.split()`, `.join()`, `.isdigit()`, f-strings | clean and format text with methods that return new strings |
| 3 | `s[start:stop]`, `s[-n:]` | cut out a part by position |
| 4 | methods and slices inside a loop, with an `if` | apply the cleaning to every messy line |

---

## <font color='blue'>How: Walking Through the Sorting Centre</font>

```mermaid
flowchart LR
    A["Topic 1<br>Index and join"] --> B["Topic 2<br>String methods"]
    B --> C["Topic 3<br>Slices"]
    C --> D["Topic 4<br>Messy addresses"]
    D --> E["Closing<br>Draft versus fixed"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Read a Tracking ID Character by Character, and Build Labels</font> `24 min`

> <font color='purple'>**A tracking ID is a row of characters. Can we count them and point to one, as we did with a list?**</font>

A **string** is text inside quotes. Each character, including spaces and dashes, has a position from 0, just like a list.

### <font color='green'>Example: index into a tracking ID</font>

> <font color='purple'>**How long is the ID, and what are its first, last and fifth characters?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to count the characters before running. Common answer: 16, forgetting the three dashes. Answer: 19.

```python
tracking = "DLV-2026-BLR-004521"
print(len(tracking))
print(tracking[0])
print(tracking[-1])
print(tracking[4])
```

**Output**

```
19
D
1
2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `len()` counts every character: 16 letters and digits plus 3 dashes.
- **Lines 3 and 4** Position 0 is "D", and −1 is the last character, "1".
- **Line 5** Position 4 is the character after the first dash, the "2" of 2026.

### <font color='green'>Extending it: join strings into a label</font>

> <font color='purple'>**How do we print "Bengaluru 560034" on the parcel label?**</font>

```python
city = "Bengaluru"
pin = "560034"
label = city + " " + pin
print(label)
print("-" * 20)
print("Parcel for " + city + ", " + str(3) + " items")
```

**Output**

```
Bengaluru 560034
--------------------
Parcel for Bengaluru, 3 items
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `+` joins strings end to end. The `" "` adds the space, because `+` adds nothing on its own.
- **Line 5** `*` repeats a string: 20 dashes for a divider line.
- **Line 6** A number must be turned into text with `str()` before it can be joined, as in the session on data types.

### <font color='green'>Extending it: strings can't be changed in place</font>

> <font color='purple'>**Can we change the first letter of the ID, as we changed an item in a list?**</font>

```python
tracking[0] = "X"
```

**Output** (last line of the error)

```
TypeError: 'str' object does not support item assignment
```

#### <font color='#c2410c'>Logic Explanation</font>

- Strings are **immutable**: once made, they can't be changed. Lists can.
- Every cleaning step therefore makes a **new** string. Store it, for example `name = name.strip()`, or the change is lost.

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
code = "PNQ-411038"
print(code[4] + code[-1])
```

**Options:**
- A) 12
- B) 48
- C) -8
- D) 4 8

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: `+` on two strings joins them. It doesn't add them as numbers.
- **B)** Correct: position 4 is "4" (after "PNQ-") and −1 is "8". Joined, they give "48".
- **C)** Wrong: position 3 is the dash, not position 4.
- **D)** Wrong: `+` adds no space between the two strings.

---

## <font color='blue'>Topic 2: Tidy Names, Phones and Addresses with String Methods</font> `34 min`

> <font color='purple'>**Senders type in every style: extra spaces, random capitals, dashes in phone numbers. What tools tidy text?**</font>

A **string method** is a function that belongs to strings, called with a dot: `name.strip()`. Each method returns a **new** string, so you can chain them: `name.strip().title()`.

### <font color='green'>Example: spaces and capitals</font>

> <font color='purple'>**A customer typed "  aDITI sHARMA  ". How do we print "Aditi Sharma"?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The square brackets in lines 2 and 3 make the hidden spaces visible. Ask learners to count the spaces before and after.

```python
name = "  aDITI sHARMA  "
print("[" + name + "]")
print("[" + name.strip() + "]")
print(name.strip().title())
print(name.strip().upper())
print(name.strip().lower())
```

**Output**

```
[  aDITI sHARMA  ]
[aDITI sHARMA]
Aditi Sharma
ADITI SHARMA
aditi sharma
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `.strip()` removes spaces from both ends, not from the middle.
- **Line 4** `.title()` makes the first letter of each word a capital and the rest small.
- **Lines 5 and 6** `.upper()` and `.lower()` change every letter. `.lower()` is the safe way to compare text typed in different styles.

### <font color='green'>Extending it: replace, and check for digits</font>

> <font color='purple'>**Phones arrive as "+91-98450 12345". How do we keep only the 10 digits?**</font>

```python
phone = "+91-98450 12345"
digits = phone.replace("+91", "").replace("-", "").replace(" ", "")
print(digits)
print(len(digits), digits.isdigit())
```

**Output**

```
9845012345
10 True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `.replace(old, new)` swaps every copy of `old`. Replacing with `""` deletes it. Three chained calls remove the country code, the dash and the space.
- **Line 4** `.isdigit()` is True only if every character is a digit. It is a quick check that cleaning worked.

### <font color='green'>Extending it: split a line into parts, and join them back</font>

> <font color='purple'>**How do we break an address at its commas?**</font>

```python
address = "12 MG Road, Koramangala, Bengaluru 560034"
parts = address.split(", ")
print(parts)
print(parts[-1])
print(" | ".join(parts))
```

**Output**

```
['12 MG Road', 'Koramangala', 'Bengaluru 560034']
Bengaluru 560034
12 MG Road | Koramangala | Bengaluru 560034
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `.split(", ")` cuts the string at every ", " and gives a list. With no argument, `.split()` cuts at any run of spaces.
- **Line 4** The last part holds the city and the PIN.
- **Line 5** `" | ".join(list)` is the reverse: it glues a list of strings with the given text between them.

### <font color='green'>Extending it: format numbers into text with f-strings</font>

> <font color='purple'>**How do we print a cash-on-delivery message with the amount in rupees and paise?**</font>

```python
customer = "Aditi"
amount = 1249.5
print(f"Dear {customer}, your COD amount is Rs {amount:,.2f}")
print(f"{'Bengaluru':<12}|{'560034':>8}|")
```

**Output**

```
Dear Aditi, your COD amount is Rs 1,249.50
Bengaluru   |  560034|
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** An **f-string** starts with `f` and puts values inside `{ }`. `:,.2f` adds a comma for thousands and shows exactly 2 decimal places. No `str()` is needed.
- **Line 4** `:<12` pads to 12 characters, aligned left, and `:>8` pads to 8, aligned right. This lines up columns in a printed report.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
city = "  pune "
print(city.strip().title() + "!")
```

**Options:**
- A) Pune !
- B) pune!
- C) PUNE!
- D) Pune!

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: `.strip()` removed the trailing space, so "!" comes right after the "e".
- **B)** Wrong: `.title()` made the first letter a capital.
- **C)** Wrong: that is `.upper()`, not `.title()`.
- **D)** Correct: strip gives "pune", title gives "Pune", and "!" is joined on.

---

## <font color='blue'>Topic 3: Cut the Hub Code and the PIN Out of Longer Text</font> `24 min`

> <font color='purple'>**The tracking ID packs four facts into one line. How do we cut each one out?**</font>

A **slice** of a string works exactly like a slice of a list: `s[start:stop]` stops before `stop`.

### <font color='green'>Example: the four parts of a tracking ID</font>

> <font color='purple'>**Where do the courier code, the year, the hub and the number sit?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Write the positions under the ID on the board: D=0, L=1, V=2, dash=3, then 2026 is 4 to 7.

```python
tracking = "DLV-2026-BLR-004521"
print(tracking[0:3])
print(tracking[4:8])
print(tracking[9:12])
print(tracking[-6:])
```

**Output**

```
DLV
2026
BLR
004521
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Positions 0 to 2.
- **Lines 3 and 4** Each slice skips the dash before it, so it starts one position after the dash.
- **Line 5** `-6:` means "the last 6 characters". The leading zeros stay, because this is text, not a number.

### <font color='green'>Extending it: split is safer than counting positions</font>

> <font color='purple'>**What if a hub code had 4 letters one day?**</font>

```python
print(tracking.split("-"))
print(tracking.split("-")[2])
```

**Output**

```
['DLV', '2026', 'BLR', '004521']
BLR
```

#### <font color='#c2410c'>Logic Explanation</font>

- Slicing by position works only when every part has a fixed length.
- `.split("-")` cuts at the dashes, so it works for parts of any length. Use slices for fixed formats and `.split()` for text with separators.

### <font color='green'>Extending it: the PIN as the last 6 characters</font>

> <font color='purple'>**For Aditi's address, does `[-6:]` give the PIN and its hub prefix?**</font>

```python
address = "12 MG Road, Koramangala, Bengaluru 560034"
pin = address[-6:]
print(pin)
print(pin[:3])
```

**Output**

```
560034
560
```

> <font color='green'>**Result**</font> It works here, because the PIN is the very last thing in this address. That is the assumption the first sorting code made for every address.

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
word = "Koramangala"
print(word[:4] + word[-2:])
```

**Options:**
- A) Korala
- B) Koraala
- C) Kormla
- D) Koram la

**Correct Answer:** A

**Explanation:**
- **A)** Correct: `[:4]` is "Kora" and `[-2:]` is "la". Joined, they make "Korala".
- **B)** Wrong: this takes the last 3 characters, "ala".
- **C)** Wrong: `[:4]` keeps 4 characters, "Kora", not 3.
- **D)** Wrong: `+` adds no space, and `[:4]` stops before position 4.

---

## <font color='blue'>Topic 4: Pull the Right PIN Out of 4 Messy Addresses</font> `26 min`

> <font color='purple'>**Real senders add spaces, full stops, the word "PIN" and landmarks. Does `[-6:]` still work?**</font>

### <font color='green'>Example: the first sorting code on 4 addresses</font>

> <font color='purple'>**What does `[-6:]` give for each of today's four addresses?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> `repr()` prints a string with its quotes, so trailing spaces become visible. Ask learners to predict Faisal's result first.

```python
addresses = ["12 MG Road, Koramangala, Bengaluru 560034",
             "Flat 3B, Lake Towers, Powai, Mumbai 400076 ",
             "B-104 Green Park, New Delhi, PIN 110016.",
             "56 Ring Road, Pune 411038, near Metro"]
for a in addresses:
    print(repr(a[-6:]))
```

**Output**

```
'560034'
'00076 '
'10016.'
' Metro'
```

#### <font color='#c2410c'>Logic Explanation</font>

- Only Aditi's address ends with its PIN. A trailing space, a full stop or a landmark shifts the last 6 characters.
- No error appears. The code returns text that looks almost right, which is the dangerous kind of mistake.

### <font color='green'>Extending it: find the 6-digit word instead</font>

> <font color='purple'>**What rule finds a PIN wherever it sits?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to state the rule in words first: "a PIN is a word of exactly 6 characters, all digits".

```python
for a in addresses:
    pin = "unknown"
    for word in a.replace(",", " ").replace(".", " ").split():
        if len(word) == 6 and word.isdigit():
            pin = word
    print(pin)
```

**Output**

```
560034
400076
110016
411038
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Turn commas and full stops into spaces, then `.split()` breaks the address into words and drops all the extra spaces.
- **Line 4** A word is a PIN if it has exactly 6 characters and every one is a digit. "3B", "B-104" and "Metro" fail this test.
- **Line 2** `"unknown"` stays only if no word passes, so a missing PIN is flagged rather than guessed.

### <font color='green'>Extending it: clean every phone number</font>

> <font color='purple'>**The courier texts each customer. How do we turn 4 phone styles into 10 digits?**</font>

```python
phones = ["98450 12345", "+91-9820012345", "09810012345", "9822012345"]
for p in phones:
    clean = p.replace(" ", "").replace("-", "").replace("+91", "")
    print(clean[-10:])
```

**Output**

```
9845012345
9820012345
9810012345
9822012345
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Remove spaces, dashes and the country code.
- **Line 4** `[-10:]` keeps the last 10 characters, which also drops the leading 0 in "09810012345". Slicing from the end is safe here, because cleaning has removed everything after the number.

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
a = "Pune 411038, near Metro"
print(a.split()[1].strip(","))
```

**Options:**
- A) 411038,
- B) Pune
- C) near
- D) 411038

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: `.strip(",")` removes the comma from both ends of the word.
- **B)** Wrong: "Pune" is at position 0 of the split list.
- **C)** Wrong: "near" is at position 2.
- **D)** Correct: `.split()` gives ['Pune', '411038,', 'near', 'Metro']. Position 1 is '411038,', and stripping the comma leaves '411038'.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What happens when the fixed rule sorts all 120 parcels?**</font>

The mentor ran both rules on all 120 addresses in `data/courier_parcels.csv`.

<p align="center"><img src="images/st_01_pin_by_style.png" alt="Horizontal bar chart of 120 addresses by how the PIN is written: address[-6:] gets all 63 'PIN at the very end' and all 8 'word PIN before it' right, but all 20 with trailing spaces, 11 with a full stop and 18 with text after the PIN wrong" width="900"></p>

### <font color='green'>Outcome</font>

| | First code: `address[-6:]` | Fixed: find the 6-digit word |
|:--|:-:|:-:|
| PIN read correctly | 71 of 120 | 120 of 120 |
| Sent to the manual sorting desk | 48 | 0 |
| Sent to the wrong city | 1 (Pune to Delhi) | 0 |
| Bengaluru / Mumbai / Delhi / Pune hubs | 19 / 23 / 12 / 18 | 26 / 41 / 22 / 31 |

<p align="center"><img src="images/st_02_outcome.png" alt="Grouped bar chart of where 120 parcels were sent: with address[-6:], 48 go to the manual desk; with the fixed rule, none do, and the four city hubs receive 26, 41, 22 and 31 parcels" width="900"></p>

> <font color='green'>**Therefore,**</font> the first code failed because "the last 6 characters" is a position rule, and senders don't put the PIN in a fixed position. Splitting the address into words and keeping the word that is exactly 6 digits finds the PIN wherever it is written. All 120 parcels now reach the right hub, including Isha's, which goes to Pune and not Delhi.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: Faisal's last 6 characters are "00076 ", a space and 5 digits. The trailing space pushed the "4" out of the slice.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Create, combine and index strings | A string is a row of characters with positions from 0. `+` joins, `*` repeats, and `len()` counts spaces and dashes too. Strings can't be changed in place. |
| String methods for cleaning and formatting | `.strip()`, `.title()`, `.lower()`, `.replace()`, `.split()` and `.join()` each return a new string, so store the result. f-strings such as `{amount:,.2f}` format numbers. |
| Slicing strings | `s[start:stop]` works like a list slice. Use slices for fixed formats and `.split()` when parts have separators. |
| Messy text data | Don't trust positions in typed text. Clean it, split it into words, and test each word with a rule such as "6 characters, all digits". |
| **Practical value** | Names, phones, addresses and IDs are where most messy data lives. One careful rule moved 48 parcels off the manual desk and stopped one going to the wrong city. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
