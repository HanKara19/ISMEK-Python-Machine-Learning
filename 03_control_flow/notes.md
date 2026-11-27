# Module 03 - Control Flow

## 1. Conditional Statements (if, elif, else)

Conditional statements allow a program to make decisions based on specific conditions.

For example, if it is raining, you take an umbrella. Otherwise, you take your sunglasses.

Python provides three main conditional statements:

- `if`: Executes a block of code if the condition is true.
- `elif`: Checks another condition if the previous condition is false.
- `else`: Executes a block of code if none of the previous conditions are true.

### Indentation

Python uses indentation instead of curly braces to define code blocks.

The standard indentation is four spaces. A colon (`:`) must be placed at the end of a conditional statement.

```python
if condition:
    # Execute this code if the condition is true
```

### Truthy and Falsy Values

The following values are evaluated as False:

- False
- 0
- 0.0
- Empty strings (`""`)
- Empty lists (`[]`)
- Empty dictionaries (`{}`)
- None

Non-zero numbers and non-empty strings or collections are generally evaluated as True.

### Membership Operator

The `in` operator checks whether a value exists in a collection.

The `not in` operator checks whether a value does not exist in a collection.

### Conditional Expressions (Ternary Operator)

Conditional expressions allow simple if-else statements to be written on a single line.

```python
status = "Passed" if score >= 50 else "Failed"
```

## 2. Logical Operators and Nested Conditions

Logical operators allow multiple conditions to be combined.

| Operator | Description |
|----------|-------------|
| and | Returns True if both conditions are true |
| or | Returns True if at least one condition is true |
| not | Reverses the truth value of a condition |

### Nested Conditional Statements

A nested conditional statement is an if statement placed inside another if statement.

For example, a cinema entry system can check whether a customer has a ticket before checking their age.

### Chained Comparisons

Python allows multiple comparisons to be combined into a single expression.

```python
18 <= temperature <= 26
```

This expression checks whether the temperature is between 18 and 26, inclusive.

## 3. Conditional Statement Exercises

### Exercise 1 - Positive, Negative or Zero (Easy)

Ask the user to enter a number and determine whether it is positive, negative or zero.

### Exercise 2 - Leap Year Checker (Easy-Intermediate)

Ask the user to enter a year and determine whether it is a leap year.

A year is a leap year if:

- It is divisible by 4 but not divisible by 100.
- Or it is divisible by 400.

### Exercise 3 - Triangle Validity Checker (Intermediate)

Ask the user to enter three side lengths.

Determine whether these sides can form a triangle.

Each side must be shorter than the sum of the other two sides.

Use try-except to handle invalid numeric input.

## 4. Mini Project - User Login System

### Scenario

Create a basic user login and password verification system.

The program compares the entered credentials with predefined credentials.

### Requirements

- Request a username and password.
- Verify both credentials.
- Display a successful login message if both credentials are correct.
- Display an appropriate error message if either or both credentials are incorrect.

### Concepts Used

- Conditional statements
- Logical operators
- String comparison
- User input
- Constants

This project is intended for educational purposes. Real authentication systems should not store passwords directly in source code.

## 5. Mini Project - Cinema Ticket Price Calculator

### Scenario

Create a cinema ticket pricing system where the ticket price depends on the customer's age, student status and session time.

### Pricing Rules

| Category | Discount |
|----------|----------|
| Children under 12 | 50% |
| Seniors over 65 | 40% |
| Students aged 12-65 | 25% |
| Regular customers | 0% |
| Sessions before 12:00 | Additional 10% |

The base ticket price is 120 TL.

Age and student discounts are not combined. Only the highest applicable category discount is used.

The matinee discount is applied after the category discount.

### Input Validation

- Age must be between 0 and 120.
- Session time must be between 0 and 23.
- Invalid numeric inputs should be handled without crashing the program.

### Concepts Used

- if, elif and else
- Logical operators
- Input validation
- Arithmetic operations
- Formatted strings
- Constants

## 6. Loops and Loop Control

Loops allow repetitive tasks to be automated.

Instead of writing the same instructions multiple times, a loop executes a block of code repeatedly.

For example, a teacher grading 30 exam papers repeats the same process for every student.

### Learning Objectives

- Automate repetitive tasks.
- Process collections of data.
- Repeat operations until a condition is satisfied.
- Perform calculations automatically.
- Control the execution of loops.

## 7. For Loops

A for loop is used to iterate over a collection or repeat an operation a specific number of times.

Collections can include strings, lists and dictionaries.

### Iterating Over a List

```python
for fruit in fruits:
    print(fruit)
```

### Iterating Over a String

A for loop can access each character in a string individually.

```python
for character in "Python":
    print(character)
```

### The range() Function

The range() function generates a sequence of integers.

| Expression | Generated Values |
|------------|------------------|
| range(5) | 0, 1, 2, 3, 4 |
| range(1, 10) | 1 through 9 |
| range(1, 10, 2) | 1, 3, 5, 7, 9 |

The general syntax is:

```python
range(start, stop, step)
```

- start: Starting value.
- stop: Ending boundary, which is excluded.
- step: Difference between consecutive values.

### Counters

A counter is a variable used to track the number of iterations.

It can be increased during each iteration.

```python
counter += 1
```

### Iterating Over Dictionaries

The items() method returns the key-value pairs of a dictionary.

```python
for key, value in user.items():
    print(key, value)
```

## 8. Break and Continue in For Loops

### break

The break statement immediately terminates the current loop.

### continue

The continue statement skips the remaining instructions in the current iteration and moves to the next iteration.

## 9. While Loops

A while loop repeatedly executes a block of code as long as its condition remains True.

When the condition becomes False, the loop terminates.

### For vs. While

| For Loop | While Loop |
|----------|------------|
| Used for iterating over collections | Used for condition-based repetition |
| Useful when the number of iterations is known | Useful when the number of iterations is unknown |
| Can iterate over a range | Continues while a condition is true |

### Infinite Loops

An infinite loop occurs when the loop condition never becomes False.

To prevent infinite loops, update the variables involved in the condition.

```python
counter = 1

while counter <= 3:
    print(counter)
    counter += 1
```

An unintended infinite loop can usually be interrupted by pressing Ctrl+C in the terminal.

### Factorial Calculation

The factorial of a non-negative integer is the product of all positive integers from 1 to that number.

For example:

- 3! = 3 x 2 x 1 = 6
- 5! = 5 x 4 x 3 x 2 x 1 = 120
- 6! = 720
- 0! = 1

### Repeating User Input

A while loop can repeatedly request input until the user enters a valid value.

For example, a password verification system can continue requesting a password until the correct password is entered.

## 10. Loop Control Statements

Python provides three important control statements.

| Statement | Description |
|-----------|-------------|
| break | Immediately terminates the current loop |
| continue | Skips the current iteration |
| pass | Performs no operation and acts as a placeholder |

The pass statement is useful when Python requires a statement but the implementation has not been completed.

```python
for number in range(5):
    pass
```

## 11. Common Mistakes

### Infinite Loops

Forgetting to update the condition variable in a while loop.

### Incorrect Range Boundaries

The stop value of range() is excluded.

To include the number 10, use range(1, 11).

### Indentation Errors

Incorrect indentation can change the execution flow or produce an error.

### Resetting Counters and Accumulators

Counters and accumulator variables should generally be initialized before the loop rather than inside it.

## 12. Loop Exercises

### Exercise 1 - Even Numbers (Easy)

Ask the user to enter an integer n.

Print all even numbers from 1 to n.

### Exercise 2 - Factorial Calculator (Easy-Intermediate)

Ask the user to enter a non-negative integer and calculate its factorial.

### Exercise 3 - Prime Number Checker (Intermediate)

Ask the user to enter an integer and determine whether it is a prime number.

A prime number is greater than 1 and has exactly two positive divisors: 1 and itself.

Two approaches can be used:

- Check all possible divisors from 2 to the number itself, excluding the number.
- Check possible divisors only up to the square root of the number.

Use break when a divisor is found.

### Exercise 4 - FizzBuzz (Hard)

Print the numbers from 1 to 50.

- Print Fizz for numbers divisible by 3.
- Print Buzz for numbers divisible by 5.
- Print FizzBuzz for numbers divisible by both 3 and 5.
- Otherwise, print the number itself.

The combined condition must be checked first.

## 13. Mini Project - Number Guessing Game

### Scenario

The computer generates a random secret number between 1 and 100.

The player has seven attempts to guess the correct number.

After each incorrect guess, the program provides a hint indicating whether the secret number is higher or lower.

### Game Rules

- The secret number is randomly generated.
- The player has a maximum of seven attempts.
- Invalid numeric input does not consume an attempt.
- The game ends immediately when the correct number is guessed.
- The secret number is revealed if the player runs out of attempts.

### The random Module

Python's built-in random module provides tools for generating random values.

```python
import random

secret_number = random.randint(1, 100)
```

The randint() function generates a random integer between the specified boundaries, including both endpoints.

### Concepts Used

- for loops
- while loops
- Nested loops
- Conditional statements
- break
- Boolean variables
- Exception handling
- Random number generation
- User input

## Key Takeaways

- Conditional statements control decision-making.
- Logical operators combine multiple conditions.
- For loops iterate over collections and sequences.
- While loops repeat operations while a condition is true.
- break terminates a loop.
- continue skips an iteration.
- pass acts as a placeholder.
- Input validation improves program reliability.
- Combining conditions and loops enables the development of interactive programs.
