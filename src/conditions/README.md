# Python Conditional Statements – Practice Projects

## Project Overview

This repository contains beginner-level Python practice exercises focused on conditional statements.

The exercises demonstrate how to use `if`, `elif`, and `else` statements to make decisions based on user input and different conditions.

The goal of this project is to strengthen Python fundamentals through practical, real-world examples.

## Technologies Used

- Python 3
- Conditional Statements
- User Input (`input()`)
- Type Conversion (`int()`)
- String Methods (`capitalize()`)
- Nested If Statements
- Comparison and Logical Operators

## Project Structure

```text
conditions/
│
├── age.py
├── coffee.py
├── conditions.md
├── fruit.py
├── garde.py
├── leapyear.py
├── password.py
├── pet.py
├── tickets.py
├── transportation.py
├── weather.py
└── README.md
```

## Practice Exercises

### 1. Age Group Categorization – `age.py`
Classifies a person into an age group:
- Child: Below 13
- Teenager: 13–19
- Adult: 20–59
- Senior: 60 and above

### 2. Coffee Customization – `coffee.py`
Customizes a coffee order based on:
- Coffee size
- Whether the customer wants an extra espresso shot

### 3. Grade Calculator – `garde.py`
Calculates a student's grade based on marks:
- A: 90–100
- B: 80–89
- C: 70–79
- D: 60–69
- F: Below 60

### 4. Fruit Ripeness Checker – `fruit.py`
Checks banana ripeness based on its color:
- Green: Unripe
- Yellow: Ripe
- Brown or another color: Overripe

### 5. Leap Year Checker – `leapyear.py`
Checks whether a year is a leap year using divisibility rules:
- Divisible by 4
- Not divisible by 100, unless also divisible by 400

### 6. Password Strength Checker – `password.py`
Checks password strength based on its length:
- Below 6 characters: Weak
- 6–10 characters: Medium
- More than 10 characters: Strong

### 7. Pet Food Recommendation – `pet.py`
Recommends food based on the pet's species and age:
- Dog below 2 years: Puppy food
- Older dog: Dog food
- Cat above 5 years: Senior cat food
- Other cats: Kitten food

### 8. Movie Ticket Pricing – `tickets.py`
Calculates movie ticket prices based on:
- Adults (18 and above): $12
- Children: $8
- Wednesday discount: $2

### 9. Transportation Mode Selection – `transportation.py`
Suggests transportation based on distance:
- Below 3 km: Walk
- 3–15 km: Bike
- Above 15 km: Car

### 10. Weather Activity Suggestion – `weather.py`
Suggests an activity based on weather:
- Sunny: Go for a walk
- Rainy: Read a book
- Snowy: Build a snowman

## How to Run the Projects

### Step 1: Install Python

Make sure Python 3 is installed on your computer.

Check the installation:

```bash
python --version
```

### Step 2: Open the Project Folder

Open the project folder in VS Code or your preferred code editor.

### Step 3: Run an Exercise

For example:

```bash
python age.py
```

You can run any of the other Python files using the same approach.

## Key Python Concepts Practiced

- `if` statements
- `elif` statements
- `else` statements
- Nested conditional statements
- Logical operators (`and`, `or`)
- Comparison operators (`<`, `>`, `>=`, `==`, `!=`)
- Ternary conditional expressions
- User input and type conversion
- String methods
- Basic exception and input validation concepts

## Learning Objectives

After completing these exercises, I have practiced:

1. Making decisions using Python conditions.
2. Applying multiple conditions using `elif`.
3. Working with nested `if` statements.
4. Using logical operators to combine conditions.
5. Solving beginner-level real-world programming problems.

## Future Improvements

- Add input validation for incorrect values.
- Handle negative ages and distances.
- Validate marks between 0 and 100.
- Improve password checking with uppercase letters, numbers, and special characters.
- Convert repeated logic into reusable functions.
- Add unit tests using `pytest`.

## Author

**Python Programming Practice**

This project is part of my learning journey toward becoming a Data Engineer.