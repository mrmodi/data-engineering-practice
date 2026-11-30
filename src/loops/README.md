# Python Loops and Data Validation Practice

## Project Overview

This project contains beginner-level Python exercises focused on loops, user input validation, lists, counters, and duplicate detection.

The purpose of these exercises is to improve problem-solving skills and understand how Python handles repetitive tasks and collections of data.

## Technologies Used

- Python 3
- While Loops
- For Loops
- Lists
- Sets
- Conditional Statements
- User Input (`input()`)
- Type Conversion (`int()`)

## Project Structure

```text
python-loops-practice/
│
├── checkinput.py
├── counting.py
├── duplicate.py
└── README.md
```

## Practice Exercises

### 1. Input Validation – `checkinput.py`

**Objective:** Accept a number between 1 and 10.

**Concepts practiced:**
- `while True` loop
- `if-else` conditions
- `break` statement
- Input validation

**How it works:**
1. Asks the user to enter a number between 1 and 10.
2. Checks whether the number is within the valid range.
3. Displays a success message for valid input.
4. Repeats the process if the number is invalid.

### 2. Counting Positive Numbers – `counting.py`

**Objective:** Count and collect positive numbers from a list.

**Sample Input:**

```python
numbers = [1, -2, 3, -4, 5, 6, -7, -8, 9, 10]
```

**Expected Output:**

```text
Positive numbers count is: 6
Positive number list: [1, 3, 5, 6, 9, 10]
```

**Concepts practiced:**
- For loops
- If conditions
- Counters
- Lists
- `append()` method

### 3. Duplicate Detection – `duplicate.py`

**Objective:** Accept multiple items from the user and identify duplicate entries.

**How it works:**
1. Asks how many items the user wants to enter.
2. Collects item names using a loop.
3. Stores the items in a list.
4. Uses a set to track unique items.
5. Checks whether an item has already appeared.
6. Displays a duplicate when detected.

**Concepts practiced:**
- For loops
- Lists
- Sets
- Duplicate detection
- Membership operator (`in`)
- `append()` method
- `break` statement

## How to Run the Projects

### Step 1: Install Python

Check your Python installation:

```bash
python --version
```

### Step 2: Open the Project Folder

Open the folder in VS Code or your preferred Python editor.

### Step 3: Run Individual Exercises

Run each Python file separately:

```bash
python checkinput.py
```

```bash
python counting.py
```

```bash
python duplicate.py
```

## Key Learning Outcomes

Through these exercises, I practiced:

1. Using `while` loops for repeated input.
2. Validating user input with conditions.
3. Using `for` loops to process lists.
4. Counting elements using counters.
5. Adding elements to lists.
6. Using sets to track unique values.
7. Identifying duplicate elements.
8. Controlling loops using `break`.

## Future Improvements

- Handle non-numeric input in `checkinput.py`.
- Validate that the number of items is positive.
- Display all duplicate items instead of stopping at the first duplicate.
- Display unique items in their original order.
- Convert the exercises into reusable functions.
- Add unit tests using `pytest`.

## Author

**Python Programming Practice**

This project is part of my learning journey toward becoming a Data Engineer.