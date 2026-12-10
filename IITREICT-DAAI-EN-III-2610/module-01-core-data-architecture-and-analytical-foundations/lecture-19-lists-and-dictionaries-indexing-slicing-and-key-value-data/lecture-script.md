# <font color='#1d4ed8'>Lecture Script: Lists and Dictionaries: Indexing, Slicing, and Key-Value Data</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Store the day's shows in a list and point to one | Create and modify 1D lists and access items by index | 28 |
| 2 | Pick out a block of seats or shows | Slice a list to retrieve a range of items | 22 |
| 3 | Build the seat map and book seat C5 | Build and navigate 2D lists by row and column | 30 |
| 4 | Look up prices by row name, and see the table inside | Store and look up data with dictionaries using key-value pairs; Explain why this indexing is the direct foundation for the Pandas DataFrame work ahead | 28 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Counting from 0 is the idea learners trip over in every topic. Say "position 0" out loud each time, never "the first index is 1". Topic 3 holds the bug from the Problem Statement, so give it the most time.
> All outputs below come from a real Python 3 run. For an error, the script shows only the last line of the traceback.

---

## <font color='blue'>Scenario</font>

It is a Friday at a BookMyShow-style movie booking app. Let's call it ReelSeat. One small screen has 40 seats: rows A to E, with seats 1 to 8 in each row. A customer taps a seat label such as **C5**, and the app marks that seat as booked in its seat map.

| Row | Seat type | Price |
|:-:|:--|:-:|
| A, B | Classic | ₹180 |
| C, D | Prime | ₹250 |
| E | Recliner | ₹350 |

There are four shows today: 11:00, 14:30, 18:00 and 21:15. Each show sold 30 of its 40 seats.

> <font color="red">**🎯 Instructor Note**</font> BookMyShow is only the setting. Don't say it uses this code or this data. The 120 bookings in `data/cinema_bookings.csv` are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

The first version of the app turned a seat label into a position by counting the way people do: row C is the 3rd row and seat 5 is the 5th seat, so it looked up row 3, seat 5. It ran without an error for most seats.

But when a customer picked C5, the app said "already booked", because it was checking D6. Anyone who picked row E or seat 8 saw the app crash. Across 120 bookings that day, 37 bookings crashed and 83 marked the wrong seat. 59 of those wrong seats belonged to another customer.

> <font color='purple'>**How does Python number the items in a list and the cells in a grid, and how do we point to exactly the seat the customer chose?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "The seat map is a list of 5 rows with 8 seats each. Where is seat C5 stored?" Options: `seats[3][5]`, `seats[2][4]`, `seats[2][5]`, `seats[3][4]`. Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

In the loops session you looped over a list without looking inside it. Today we open it up. Each tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `[ ]`, `list[i]`, `list[-1]`, `len()`, `.append()`, `.index()`, `in` | an ordered row of values, each with a position from 0 |
| 2 | `list[start:stop]`, `list[:n]`, `list[n:]` | take a block of items in one step |
| 3 | a list of lists, `grid[row][col]` | a grid of rows and columns, like a seat map or a table |
| 4 | `{key: value}`, `dict[key]`, `.get()`, `.items()` | look up a value by a name instead of a position |

---

## <font color='blue'>How: Walking Through the Seat Map</font>

```mermaid
flowchart LR
    A["Topic 1<br>Lists and positions"] --> B["Topic 2<br>Slices"]
    B --> C["Topic 3<br>The 2D seat map"]
    C --> D["Topic 4<br>Dictionaries and tables"]
    D --> E["Closing<br>Draft versus fixed"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Store the Day's Shows in a List and Point to One</font> `28 min`

> <font color='purple'>**We have four show times. How do we keep them in one variable and pick out one?**</font>

A **list** keeps values in order inside square brackets. Each value has an **index**, its position, and Python counts positions from **0**.

### <font color='green'>Example: point to a show by position</font>

> <font color='purple'>**What is at position 0, position 3 and position −1?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask what `shows[3]` gives. Many learners say 18:00, counting from 1. The answer is 21:15.

```python
shows = ["11:00", "14:30", "18:00", "21:15"]
print(shows[0])
print(shows[3])
print(shows[-1])
print(len(shows))
```

**Output**

```
11:00
21:15
21:15
4
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Position 0 is the first item.
- **Line 3** With 4 items, the positions are 0, 1, 2 and 3. So position 3 is the last one.
- **Line 4** Negative positions count from the end: −1 is the last item and −2 the one before it.
- **Line 5** `len()` gives the number of items, 4. The last position is always `len − 1`.

| Show | 11:00 | 14:30 | 18:00 | 21:15 |
|:--|:-:|:-:|:-:|:-:|
| Position | 0 | 1 | 2 | 3 |
| From the end | −4 | −3 | −2 | −1 |

### <font color='green'>Extending it: change a list</font>

> <font color='purple'>**A late show is added, and the 14:30 show moves to 15:00. How do we update the list?**</font>

```python
shows.append("23:30")
shows[1] = "15:00"
print(shows)
print(len(shows))
```

**Output**

```
['11:00', '15:00', '18:00', '21:15', '23:30']
5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.append()` adds an item at the end. The list grows to 5.
- **Line 2** Assigning to a position replaces the item there. Lists can be changed after they are made.

### <font color='green'>Extending it: a position that does not exist</font>

> <font color='purple'>**With four shows, what is `shows[4]`?**</font>

```python
shows = ["11:00", "14:30", "18:00", "21:15"]
print(shows[4])
```

**Output** (last line of the error)

```
IndexError: list index out of range
```

Two safe ways to ask about a list:

```python
print("18:00" in shows)
print(shows.index("18:00"))
```

**Output**

```
True
2
```

#### <font color='#c2410c'>Code Explanation</font>

- An `IndexError` means you asked for a position past the end. With 4 items, the last position is 3.
- `in` checks whether a value is in the list. `.index()` gives the position of a value. Note that it returns 2, not 3.

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
items = [10, 20, 30, 40]
print(items[-2])
```

**Options:**
- A) 20
- B) 30
- C) 40
- D) An `IndexError`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: 20 is at position 1, which is −3 from the end.
- **B)** Correct: −1 is 40, so −2 is the one before it, 30.
- **C)** Wrong: 40 is at −1.
- **D)** Wrong: negative positions are allowed, down to −4 for a 4-item list.

---

## <font color='blue'>Topic 2: Pick Out a Block of Seats or Shows</font> `22 min`

> <font color='purple'>**The left block of row C is seats 1 to 4. How do we take all four in one step?**</font>

A **slice** takes a block of items: `list[start:stop]`. It starts at `start` and stops just before `stop`, exactly like `range(start, stop)` in the loops session.

### <font color='green'>Example: the two halves of row C</font>

> <font color='purple'>**In row C, 1 means booked and 0 means free. Which half has the free seat?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask which positions `[0:4]` covers. Expected: 0, 1, 2 and 3, which are seats 1 to 4.

```python
row_c = [1, 1, 1, 1, 0, 1, 1, 1]
print(row_c[0:4])
print(row_c[4:8])
print(row_c[-2:])
```

**Output**

```
[1, 1, 1, 1]
[0, 1, 1, 1]
[1, 1]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Positions 0 to 3, which are seats 1 to 4. All are booked.
- **Line 3** Positions 4 to 7, which are seats 5 to 8. The 0 at the start is seat 5, the only free seat in row C.
- **Line 4** `-2:` means "from the second-last to the end": seats 7 and 8.
- A slice always gives back a new list, even if it holds one item.

### <font color='green'>Extending it: leave out start or stop</font>

> <font color='purple'>**How do we get the morning shows, the evening shows, and the original list untouched?**</font>

```python
shows = ["11:00", "14:30", "18:00", "21:15"]
print(shows[:2])
print(shows[2:])
print(shows)
```

**Output**

```
['11:00', '14:30']
['18:00', '21:15']
['11:00', '14:30', '18:00', '21:15']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** No start means "from the beginning".
- **Line 3** No stop means "to the end". `[:2]` and `[2:]` split the list with no overlap.
- **Line 4** Slicing does not change the original list.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
rows = ["A", "B", "C", "D", "E"]
print(rows[1:3])
```

**Options:**
- A) ['A', 'B', 'C']
- B) ['B', 'C', 'D']
- C) ['B', 'C']
- D) ['A', 'B']

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: position 1 is "B", not "A".
- **B)** Wrong: the slice stops before position 3, so "D" is left out.
- **C)** Correct: positions 1 and 2 are "B" and "C".
- **D)** Wrong: that is `rows[0:2]`.

---

## <font color='blue'>Topic 3: Build the Seat Map and Book Seat C5</font> `30 min`

> <font color='purple'>**One row is a list. How do we hold all 5 rows, and reach one seat?**</font>

A **2D list** is a list whose items are lists. Each inner list is one row. `grid[r]` gives row `r`, and `grid[r][c]` gives the item at column `c` of that row.

### <font color='green'>Example: the seat map</font>

> <font color='purple'>**What is in row C, and is seat C5 free?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask which number reaches row C. Expected: 2, because A is 0 and B is 1.

```python
seats = [[0, 0, 1, 1, 1, 1, 0, 0],
         [0, 1, 1, 1, 1, 1, 1, 0],
         [1, 1, 1, 1, 0, 1, 1, 1],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 0, 1, 1, 0, 0, 0]]
print(len(seats), "rows,", len(seats[0]), "seats per row")
print(seats[2])
print(seats[2][4])
```

**Output**

```
5 rows, 8 seats per row
[1, 1, 1, 1, 0, 1, 1, 1]
0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 5** Five inner lists, one per row from A to E, each with 8 seats. 1 means booked and 0 means free.
- **Line 6** `len(seats)` counts the rows, and `len(seats[0])` counts the seats in the first row.
- **Line 8** `seats[2]` is row C. Then `[4]` is the fifth seat in it, C5. It holds 0, so it is free.

<p align="center"><img src="images/sm_01_seat_map.png" alt="Seat map of rows A to E and seats 1 to 8, each box labelled with its seat and its index pair; C5 is free at seats[2][4], while the draft looks at seats[3][5], which is D6 and already booked" width="900"></p>

### <font color='green'>Extending it: turn a label into positions, then book</font>

> <font color='purple'>**The customer taps "C5". How do we find its row and column, and mark it booked?**</font>

```python
row_names = ["A", "B", "C", "D", "E"]
r = row_names.index("C")
c = 5 - 1
print("C5 is at", r, c, "and holds", seats[r][c])
seats[r][c] = 1
print(seats[2])
```

**Output**

```
C5 is at 2 4 and holds 0
[1, 1, 1, 1, 1, 1, 1, 1]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `.index("C")` gives 2. The list of row names does the counting from 0 for us.
- **Line 3** Seat numbers start at 1, so subtract 1 to get the position.
- **Line 5** Assigning to `seats[r][c]` changes that one seat. Row C is now full.

### <font color='green'>Extending it: the draft's mistake</font>

> <font color='purple'>**The draft counted from 1. Which seat did it look at for C5?**</font>

> <font color="red">**🎯 Instructor Note**</font> Point at the seat map image as you run this. The draft looks one row down and one seat to the right.

```python
r = row_names.index("C") + 1
c = 5
print("Draft looks at", r, c, "which holds", seats[r][c])
```

**Output**

```
Draft looks at 3 5 which holds 1
```

And for seat E8, the last seat in the screen:

```python
r = row_names.index("E") + 1
c = 8
print(seats[r][c])
```

**Output** (last line of the error)

```
IndexError: list index out of range
```

#### <font color='#c2410c'>Logic Explanation</font>

- `seats[3][5]` is row D, seat 6. It is booked, so the customer was told C5 was taken.
- Row E is at position 4. The draft asked for position 5, which does not exist, so it crashed.
- Every lookup was off by one row and one seat. Only the ones that ran past the edge showed an error.

### <font color='green'>Extending it: loop over the rows</font>

> <font color='purple'>**How many free seats are left in each row?**</font>

```python
for i in range(len(seats)):
    print(row_names[i], seats[i].count(0), "free")
```

**Output**

```
A 4 free
B 2 free
C 0 free
D 4 free
E 6 free
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `range(len(seats))` gives 0 to 4, one number per row.
- **Line 2** The same `i` picks the row name and the row. `.count(0)` counts the free seats in that row. Row C shows 0 because C5 was just booked.

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
grid = [[5, 6, 7],
        [8, 9, 10]]
print(grid[1][0])
```

**Options:**
- A) 6
- B) 5
- C) 9
- D) 8

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: this reads `[1]` as the column and `[0]` as the row. The row comes first.
- **B)** Wrong: 5 is `grid[0][0]`.
- **C)** Wrong: 9 is `grid[1][1]`.
- **D)** Correct: `grid[1]` is the second row, `[8, 9, 10]`, and position 0 in it is 8.

---

## <font color='blue'>Topic 4: Look Up Prices by Row Name, and See the Table Inside</font> `28 min`

> <font color='purple'>**The price depends on the row letter. Do we need to remember which position holds row E's price?**</font>

A **dictionary** stores **key-value pairs**. You look up a value by its key, such as a row letter, not by a position. Keys must be unique.

### <font color='green'>Example: prices by row</font>

> <font color='purple'>**What does a Prime seat in row C cost, and how do we change the recliner price?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask what `len(prices)` counts. Answer: the keys, so 5.

```python
prices = {"A": 180, "B": 180, "C": 250, "D": 250, "E": 350}
print(prices["C"])
prices["E"] = 380
print(prices["E"])
print(len(prices))
```

**Output**

```
250
380
5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Curly brackets, with `key: value` pairs separated by commas.
- **Line 2** Square brackets with a key give its value. No counting is needed.
- **Line 3** Assigning to an existing key replaces its value. Assigning to a new key adds a pair.

### <font color='green'>Extending it: a key that does not exist</font>

> <font color='purple'>**There is no row G. What happens if we ask for it?**</font>

```python
print(prices.get("G", 0))
print("G" in prices)
print(prices["G"])
```

**Output** (two lines, then the last line of the error)

```
0
False
KeyError: 'G'
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.get(key, default)` returns the default when the key is missing, with no error.
- **Line 2** `in` checks the keys.
- **Line 3** Square brackets with a missing key give a `KeyError`. It is the dictionary version of `IndexError`.

### <font color='green'>Extending it: one booking as a dictionary</font>

> <font color='purple'>**How do we keep all the details of one booking together?**</font>

```python
booking = {"id": "BK1047", "show": "18:00", "seat": "C5", "price": 250}
for key, value in booking.items():
    print(key, ":", value)
```

**Output**

```
id : BK1047
show : 18:00
seat : C5
price : 250
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Each field of the booking has a name. This is one row of a table, with column names.
- **Line 2** `.items()` gives each key and its value together, one pair per round.

### <font color='green'>Extending it: the table inside a dictionary of lists</font>

> <font color='purple'>**What if each key holds a whole column of values?**</font>

> <font color="red">**🎯 Instructor Note**</font> This is the bridge to pandas. Keep it short and come back to the table below at the start of the pandas sessions.

```python
table = {"seat": ["C5", "A3", "E4"],
         "price": [250, 180, 350]}
print(table["price"])
print(table["price"][1])
print(table["seat"][0:2])
```

**Output**

```
[250, 180, 350]
180
['C5', 'A3']
```

#### <font color='#c2410c'>Logic Explanation</font>

- A dictionary whose values are equal-length lists is a table: each key is a **column name**, and each list position is a **row**.
- `table["price"][1]` means "the price column, row 1". That is a column by name, then a row by position, which is exactly how a pandas DataFrame is read.

| Today in plain Python | In a pandas DataFrame |
|:--|:--|
| `list[2]`, a position from 0 | `.iloc[2]`, a row by position |
| `list[0:2]`, a slice | `.iloc[0:2]`, the first two rows |
| `grid[r][c]`, row then column | `.iloc[r, c]`, row then column |
| `dict["price"]`, a value by key | `df["price"]`, a column by name |
| a dictionary of lists | the shape of a DataFrame |

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
d = {"A": 180, "C": 250}
print(d["C"] + d.get("B", 0))
```

**Options:**
- A) 250
- B) 430
- C) A `KeyError`
- D) 180

**Correct Answer:** A

**Explanation:**
- **A)** Correct: `d["C"]` is 250, and `d.get("B", 0)` gives 0 because "B" is not a key.
- **B)** Wrong: this adds A's price, but the code asks for B.
- **C)** Wrong: `.get()` never raises a `KeyError`. Only `d["B"]` would.
- **D)** Wrong: 180 is A's price, which is not used.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**Does the fixed lookup find the right position for every kind of seat?**</font>

```python
row_names = ["A", "B", "C", "D", "E"]
for seat in ["C5", "A1", "E8"]:
    r = row_names.index(seat[0])
    c = int(seat[1:]) - 1
    print(seat, "->", r, c)
```

**Output**

```
C5 -> 2 4
A1 -> 0 0
E8 -> 4 7
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** A string can be indexed like a list: `seat[0]` is the row letter.
- **Line 4** `seat[1:]` is a slice of the string, the seat number as text. `int()` turns it into a number, then subtract 1.
- A1 maps to the first cell, `[0][0]`, and E8 to the last, `[4][7]`. Both are inside the grid.

### <font color='green'>Outcome</font>

The mentor ran both lookups on all 120 bookings in `data/cinema_bookings.csv`:

| | Draft (counting from 1) | Fixed (counting from 0) |
|:--|:-:|:-:|
| Row position for "C" | 3 | 2 |
| Seat position for "5" | 5 | 4 |
| Bookings that crashed (row E or seat 8) | 37 | 0 |
| Bookings that marked the wrong seat | 83 | 0 |
| ...of which the wrong seat was someone else's | 59 | 0 |
| Bookings marked on the right seat | 0 | 120 |

<p align="center"><img src="images/sm_02_outcome.png" alt="Stacked bar chart for four shows, 30 bookings each: the draft lookup gets all 30 wrong in every show, split into bookings marked on another customer's seat, bookings marked on an empty wrong seat, and crashes" width="900"></p>

> <font color='green'>**Therefore,**</font> the draft failed because Python counts positions from 0 and the draft counted from 1. Every booking landed one row down and one seat to the right, or past the edge of the grid. Turning the row letter into a position with `.index()` and subtracting 1 from the seat number puts all 120 bookings on the seat the customer chose.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: C5 is `seats[2][4]`. Row C is position 2 because A is 0, and seat 5 is position 4.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| 1D lists: create, modify, index | Positions start at 0, and the last is `len − 1` or −1. `.append()` adds, assignment replaces, and a position past the end gives `IndexError`. |
| Slicing | `list[start:stop]` stops before `stop`. Leaving out start or stop means "from the beginning" or "to the end". The original list is unchanged. |
| 2D lists | A list of rows. `grid[r][c]` is row first, then column, both from 0. Convert labels such as "C5" carefully. |
| Dictionaries | `{key: value}` looks up by name. `.get(key, default)` avoids a `KeyError`, and `.items()` loops over the pairs. |
| Why this is the foundation for pandas | A dictionary of equal-length lists is a table. Pandas reads columns by name like a dictionary and rows by position like a list. |
| **Practical value** | Every seat map, timetable and spreadsheet is a grid read by row and column. Getting the counting right is the difference between 120 correct bookings and 37 crashes. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
