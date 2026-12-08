# Python Loops and Data Validation Practice

A collection of practical Python exercises focused on loops, input validation, data processing and duplicate detection.

## 1. Project Overview

This project was developed as part of my structured 60-day Data Engineering learning roadmap.

The exercises demonstrate how Python handles repetitive operations, validates user input, processes collections of data, counts records and identifies duplicate values.

The objective is to strengthen Python programming fundamentals and develop problem-solving skills required for more advanced data processing and data quality workflows.

## 2. Technologies and Concepts Used

| Technology / Concept | Purpose |
|---|---|
| Python 3 | Programming and data processing |
| While loops | Repeated execution and input validation |
| For loops | Iterating through collections |
| Lists | Storing and processing multiple values |
| Sets | Tracking unique values |
| Conditional statements | Applying validation rules |
| Counters | Counting matching elements |
| input() | Accepting user input |
| int() | Numeric type conversion |
| Membership operators | Checking whether values already exist |
| break | Controlling loop execution |

## 3. Project Structure

```text
python-loops-practice/
│
├── checkinput.py
├── counting.py
├── duplicate.py
└── README.md
```

### File Responsibilities

| File | Purpose |
|---|---|
| checkinput.py | Range-based user input validation |
| counting.py | Counting and collecting positive numbers |
| duplicate.py | Identifying duplicate entries using sets |
| README.md | Project documentation and execution instructions |

## 4. Practice Exercises Summary

| No. | Exercise | Python File | Main Concept |
|---:|---|---|---|
| 1 | Input Validation | checkinput.py | While loops and validation |
| 2 | Counting Positive Numbers | counting.py | Iteration, filtering and counters |
| 3 | Duplicate Detection | duplicate.py | Lists, sets and membership checking |

## 5. Detailed Practice Exercises

### 5.1 Input Validation — checkinput.py

**Objective:** Accept a valid number between 1 and 10.

#### How It Works

1. Ask the user to enter a number between 1 and 10.
2. Convert the entered value into an integer.
3. Check whether the number is within the valid range.
4. Display a success message when the number is valid.
5. Exit the loop using the break statement.
6. Repeat the input process when the number is outside the valid range.

#### Validation Rules

| Input | Expected Behavior |
|---|---|
| Below 1 | Reject and request another input |
| Between 1 and 10 | Accept and exit the loop |
| Above 10 | Reject and request another input |

#### Concepts Practised

- while True loops
- Conditional statements
- Comparison operators
- Range-based validation
- User input
- Numeric type conversion
- Loop termination using break

#### Data Engineering Application

Similar validation logic can be used to check whether numeric values fall within acceptable business-defined ranges before further processing.

Examples include validating employee ages, product quantities and customer tenure.

### 5.2 Counting Positive Numbers — counting.py

**Objective:** Identify, count and collect positive numbers from a list.

#### Sample Input

```python
numbers = [1, -2, 3, -4, 5, 6, -7, -8, 9, 10]
```

#### Expected Output

```text
Positive numbers count is: 6
Positive number list: [1, 3, 5, 6, 9, 10]
```

#### How It Works

1. Iterate through the list using a for loop.
2. Check whether each number is greater than zero.
3. Increment the counter when a positive number is identified.
4. Append the positive number to a separate list.
5. Display the final count and filtered list.

#### Expected Results

| Metric | Result |
|---|---:|
| Total input values | 10 |
| Positive numbers | 6 |
| Negative numbers | 4 |
| Zero values | 0 |
| Positive values collected | 6 |

#### Concepts Practised

- For loops
- Conditional statements
- List iteration
- Counters
- Data filtering
- List append() method
- Numeric comparisons

#### Data Engineering Application

This exercise demonstrates basic record filtering and aggregation.

Similar logic can be used to:

- Count valid records.
- Identify invalid numeric values.
- Separate records based on conditions.
- Calculate basic data quality metrics.
- Collect records that satisfy business rules.

### 5.3 Duplicate Detection — duplicate.py

**Objective:** Accept multiple items from the user and identify duplicate entries.

#### How It Works

1. Ask the user how many items they want to enter.
2. Collect item names using a loop.
3. Store the entered items in a list.
4. Create a set to track previously encountered items.
5. Check whether each item already exists in the set.
6. Display the duplicate when one is detected.
7. Stop the duplicate detection process using break.

#### Illustrative Example

Input items:

```python
["Laptop", "Mouse", "Keyboard", "Mouse"]
```

Expected duplicate:

```text
Mouse
```

#### Concepts Practised

- For loops
- Lists
- Sets
- Duplicate detection
- Membership operator (in)
- List append() method
- Set operations
- Conditional statements
- Loop termination

#### Data Engineering Application

Duplicate detection is an important component of data quality management.

Similar logic can be applied to identify:

- Duplicate customer IDs.
- Duplicate employee IDs.
- Repeated transaction identifiers.
- Duplicate product records.
- Repeated records received from external data sources.

The current exercise demonstrates the foundational logic behind duplicate detection before applying more advanced techniques using Pandas and SQL.

## 6. Installation and Setup

### Prerequisites

- Python 3
- Git
- VS Code or another Python development environment

These exercises use built-in Python functionality and do not require additional third-party libraries.

### Step 1: Clone the Repository

```bash
git clone https://github.com/mrmodi/data-engineering-practice.git
```

### Step 2: Navigate to the Repository

```bash
cd data-engineering-practice
```

### Step 3: Verify Python Installation

```bash
python --version
```

### Step 4: Open the Project Directory

Locate and open the python-loops-practice directory within the repository.

## 7. How to Run the Exercises

Each Python script can be executed independently from the project directory.

### Run Input Validation

```bash
python checkinput.py
```

### Run Positive Number Counting

```bash
python counting.py
```

### Run Duplicate Detection

```bash
python duplicate.py
```

Follow the terminal prompts where user input is required.

## 8. Key Python Concepts Practised

- While loops
- For loops
- Conditional statements
- List iteration
- Lists and sets
- Counters and accumulators
- Membership checking
- Numeric comparisons
- User input validation
- Type conversion
- Data filtering
- Duplicate detection
- Loop control using break

## 9. Data Engineering Skills Demonstrated

| Skill Area | Practical Implementation |
|---|---|
| Data validation | Checking numeric values against acceptable ranges |
| Data filtering | Selecting positive values from a collection |
| Data aggregation | Counting records that satisfy a condition |
| Duplicate detection | Identifying repeated values using sets |
| Data processing | Iterating through collections |
| Data collection | Storing user-provided values in lists |
| Business rules | Applying conditional logic |
| Data quality fundamentals | Identifying invalid or repeated values |

These foundational concepts support more advanced data engineering implementations involving Pandas, SQL, database validation and data quality pipelines.

## 10. Learning Outcomes

Through these exercises, I developed practical experience in:

- Using while loops for repeated operations.
- Validating user input using conditional statements.
- Processing collections using for loops.
- Counting records that satisfy specific conditions.
- Collecting filtered values into lists.
- Using sets to track unique values.
- Identifying duplicate entries.
- Controlling loop execution using break.
- Applying basic data validation and filtering logic.
- Developing problem-solving skills for data processing tasks.

## 11. Project Achievements

| Metric | Result |
|---|---|
| Practice exercises | 3 |
| Programming language | Python |
| External dependencies | None required |
| Primary learning areas | Loops, filtering and validation |
| Execution method | Independent Python scripts |
| Difficulty level | Beginner |
| Project status | Completed |

## 12. Current Limitations

- The input validation exercise does not handle non-numeric input.
- The duplicate detection exercise stops after identifying the first duplicate.
- The number of items entered may require additional validation.
- Data is processed in memory without persistent storage.
- Processing logic is not yet organized into reusable functions.
- Automated unit tests are not currently implemented.

## 13. Future Improvements

- Handle non-numeric input using exception handling.
- Validate that the number of items entered is positive.
- Identify and display all duplicate items.
- Calculate the frequency of repeated values.
- Display unique items while preserving their original order.
- Convert processing logic into reusable Python functions.
- Add automated unit tests using Pytest.
- Extend validation logic to structured CSV datasets.
- Apply these concepts to larger data quality exercises.

These improvements are planned extensions and are not part of the current implementation.

## 14. Author

**Manan Modi**

GitHub: [@mrmodi](https://github.com/mrmodi)

Main Repository: [Data Engineering Practice](https://github.com/mrmodi/data-engineering-practice)

**Career Focus:** Junior Data Engineer

**Technical Focus:** Python | Data Processing | Data Validation | Data Quality | Data Engineering

---

*This project is part of my structured 60-day Data Engineering learning roadmap, focusing on practical programming, problem-solving and building strong data processing fundamentals.*