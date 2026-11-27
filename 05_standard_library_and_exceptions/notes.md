# Module 05 - Standard Library and Exception Handling

## 1. Python Standard Library

The Python Standard Library is a collection of built-in modules and packages that come with Python.

These modules can be imported directly without installing additional packages using pip.

This module introduces:

- math
- random
- time
- datetime
- Exception handling

## 2. The math Module

The math module provides mathematical functions and constants for scientific calculations, geometry and rounding operations.

Python also provides built-in mathematical functions such as round(), abs() and pow().

### Importing a Module

There are several ways to import a module or its functions.

Import the entire module:

```python
import math

math.factorial(6)
```

Import a specific function:

```python
from math import factorial

factorial(5)
```

Import multiple functions:

```python
from math import factorial, sqrt
```

Import all public members:

```python
from math import *
```

Wildcard imports are generally discouraged because they can cause naming conflicts and make code harder to understand.

### Mathematical Functions

| Function | Description |
|----------|-------------|
| math.factorial(x) | Calculates the factorial of a non-negative integer |
| math.sqrt(x) | Calculates the square root |
| math.ceil(x) | Rounds upward to the nearest integer |
| math.floor(x) | Rounds downward to the nearest integer |
| math.fabs(x) | Returns the absolute value as a float |
| math.pow(x, y) | Raises x to the power of y and returns a float |
| math.log(x) | Calculates the natural logarithm |
| math.log10(x) | Calculates the base-10 logarithm |
| math.log2(x) | Calculates the base-2 logarithm |

### Mathematical Constants

| Constant | Description |
|----------|-------------|
| math.pi | The mathematical constant pi |
| math.e | Euler's number |

### Factorial

The factorial of a non-negative integer is the product of all positive integers from 1 to that number.

For example:

- 5! = 120
- 6! = 720
- 0! = 1

### Square Root

The sqrt() function returns the square root of a number as a float.

```python
math.sqrt(4)
```

Result: 2.0

Passing a negative number to math.sqrt() raises a ValueError.

### Rounding Negative Numbers

The floor() and ceil() functions follow the mathematical number line.

For example:

- math.floor(-2.3) returns -3.
- math.ceil(-2.3) returns -2.

## 3. The random Module

The random module provides tools for generating pseudo-random numbers, selecting elements and performing simulations.

Common use cases include:

- Games
- Simulations
- Random sampling
- Test data generation
- Random selection

The random module is not suitable for cryptographic security.

### Random Number Generation

| Function | Description |
|----------|-------------|
| random.random() | Generates a float between 0.0 inclusive and 1.0 exclusive |
| random.uniform(a, b) | Generates a random float between a and b |
| random.randint(a, b) | Generates a random integer including both boundaries |
| random.randrange(start, stop, step) | Selects a random number from a range |

### random.random()

Generates a pseudo-random floating-point number.

```python
random.random()
```

The result is greater than or equal to 0.0 and less than 1.0.

### random.uniform()

Generates a random floating-point number within a specified interval.

```python
random.uniform(1, 5)
```

### random.randint()

Generates a random integer between two inclusive boundaries.

```python
random.randint(1, 6)
```

This expression can be used to simulate rolling a six-sided die.

### random.randrange()

Selects a random value from a specified range.

```python
random.randrange(1, 10, 2)
```

Possible results:

1, 3, 5, 7, 9

### Random Selection and Sampling

| Function | Description |
|----------|-------------|
| random.choice(sequence) | Selects one random element |
| random.shuffle(list) | Randomly rearranges a list in place |
| random.sample(population, k) | Selects k elements without replacement |

### random.choice()

Selects one element from a non-empty sequence.

```python
colors = ["Black", "White", "Blue"]

print(random.choice(colors))
```

### random.shuffle()

Changes the order of elements in an existing list.

It modifies the original list and returns None.

### random.sample()

Returns a new list containing randomly selected elements without replacement.

The original collection is not modified.

```python
random.sample(colors, 2)
```

## 4. Dice Roll Simulation

A dice roll can be simulated using random.randint(1, 6).

A dictionary can be used to store the frequency of each possible result.

### Experimental Probability

Experimental probability is calculated by dividing the number of occurrences of an event by the total number of trials.

Experimental Probability = Event Count / Total Trials

For a fair six-sided die, the theoretical probability of each outcome is 1/6.

Experimental results may differ from theoretical probabilities because of randomness.

As the number of trials increases, experimental frequencies generally become closer to theoretical probabilities.

## 5. Double Six Dice Simulation

This simulation rolls two dice repeatedly until both dice show six a total of ten times.

The program tracks:

- The number of double-six outcomes.
- The total number of trials.

A while loop continues until the target number of successful outcomes is reached.

The break statement terminates the loop.

## 6. The time Module

The time module provides functions for working with timestamps, execution time and program delays.

### Unix Epoch

The Unix epoch begins on January 1, 1970, at 00:00:00 UTC.

The time.time() function returns the number of seconds elapsed since the Unix epoch.

### Common time Functions

| Function | Description |
|----------|-------------|
| time.time() | Returns the current Unix timestamp |
| time.ctime() | Converts a timestamp into a readable local-time string |
| time.localtime() | Returns local time as a struct_time object |
| time.asctime() | Converts a time structure into a readable string |
| time.strftime() | Formats time information into a string |
| time.sleep(seconds) | Pauses program execution |

### Measuring Execution Time

Execution time can be estimated by recording the start and end timestamps of an operation.

```python
start_time = time.time()

# Perform an operation.

end_time = time.time()

elapsed_time = end_time - start_time
```

This technique is useful for basic performance comparisons.

### time.ctime()

Without an argument, ctime() returns the current local date and time as a string.

A specific timestamp can also be converted.

```python
time.ctime(10000)
```

### time.localtime()

Returns a struct_time object containing information such as:

- Year
- Month
- Day
- Hour
- Minute
- Second
- Weekday
- Day of the year

### time.sleep()

Pauses the execution of the program for a specified number of seconds.

```python
time.sleep(3)
```

## 7. Date and Time Formatting

The strftime() function converts date and time information into a formatted string.

### Common Format Specifiers

| Specifier | Description |
|-----------|-------------|
| %Y | Four-digit year |
| %y | Two-digit year |
| %m | Month number |
| %d | Day of the month |
| %H | Hour in 24-hour format |
| %M | Minute |
| %S | Second |
| %A | Full weekday name |
| %a | Abbreviated weekday name |
| %B | Full month name |
| %b | Abbreviated month name |

Example:

```python
time.strftime("%d:%m:%Y %H:%M:%S")
```

## 8. The datetime Module

The datetime module provides classes for working with dates, times and time intervals.

It is particularly useful for calendar operations, date arithmetic and date formatting.

### Main Classes

| Class | Description |
|-------|-------------|
| date | Represents a calendar date |
| datetime | Represents a date and time |
| timedelta | Represents a time duration |

### date.today()

Returns the current local date.

```python
from datetime import date

today = date.today()
```

Individual date components can be accessed using:

- today.year
- today.month
- today.day

### datetime.now()

Returns the current local date and time.

```python
from datetime import datetime

current_time = datetime.now()
```

Individual components can be accessed using:

- current_time.year
- current_time.month
- current_time.day
- current_time.hour
- current_time.minute
- current_time.second

### timedelta

Represents a duration that can be added to or subtracted from date and datetime objects.

```python
from datetime import datetime, timedelta

current_time = datetime.now()

duration = timedelta(days=7, hours=5, seconds=69)

future_time = current_time + duration
past_time = current_time - duration
```

## 9. strftime() and strptime()

### strftime()

Converts a date or datetime object into a formatted string.

### strptime()

Parses a formatted string and converts it into a datetime object.

Example:

```python
datetime.strptime("27/11/2026", "%d/%m/%Y")
```

### Difference Between time and datetime

| time | datetime |
|------|----------|
| Focuses on timestamps and system time | Focuses on calendar dates and time objects |
| Measures execution time | Performs date arithmetic |
| Supports program delays | Supports date and time formatting |
| Provides time.sleep() | Provides timedelta |

## 10. Exercise - Counting Sundays

Determine how many months started on a Sunday between January 1, 1901, and December 31, 2000, inclusive.

### Solution Approach

- Iterate through the years from 1901 to 2000.
- Iterate through all twelve months.
- Create a datetime object for the first day of each month.
- Check its weekday using weekday().
- Increase the counter whenever the first day is Sunday.

### weekday() Values

| Value | Day |
|-------|-----|
| 0 | Monday |
| 1 | Tuesday |
| 2 | Wednesday |
| 3 | Thursday |
| 4 | Friday |
| 5 | Saturday |
| 6 | Sunday |

This exercise combines nested loops, conditional statements and the datetime module.

## 11. Exception Handling

An exception occurs when a program encounters an unexpected situation during execution.

Examples include:

- Dividing a number by zero.
- Converting invalid text into an integer.
- Accessing a variable that has not been defined.
- Accessing an invalid list index.
- Attempting to open a nonexistent file.

An unhandled exception can terminate program execution.

Exception handling allows a program to respond to errors in a controlled manner.

## 12. try and except

The try block contains code that may raise an exception.

The except block executes when a matching exception occurs.

```python
try:
    number = int(input("Enter an integer: "))
    print(number * 2)

except ValueError:
    print("Please enter a valid integer.")
```

If no exception occurs, the except block is skipped.

## 13. Common Exception Types

| Exception | Description |
|-----------|-------------|
| ValueError | A value is inappropriate for an operation |
| TypeError | An operation receives an incompatible data type |
| ZeroDivisionError | A number is divided by zero |
| NameError | An undefined variable or name is accessed |
| IndexError | A sequence index is out of range |
| FileNotFoundError | A requested file cannot be found |
| KeyError | A dictionary key does not exist |
| AttributeError | An object does not have the requested attribute |

## 14. Multiple except Blocks

Different exception types can be handled separately.

```python
try:
    # Code that may raise an exception.

    pass

except ZeroDivisionError:
    print("Division by zero is not allowed.")

except NameError:
    print("The variable has not been defined.")

except IndexError:
    print("The index is out of range.")
```

Multiple exception types can also be grouped into a single except block.

```python
except (ValueError, TypeError):
    print("Invalid value or data type.")
```

## 15. General Exception Handling

The Exception class can catch most commonly encountered exceptions.

```python
try:
    result = 5 / 0

except Exception:
    print("An unexpected error occurred.")
```

### Exception Order

Specific exception handlers should appear before general exception handlers.

Python executes the first matching except block.

If except Exception appears first, more specific handlers below it will not handle exceptions that have already matched Exception.

## 16. The else Block

The else block executes only when the try block completes without raising an exception.

It is useful for separating successful operations from error-handling logic.

```python
try:
    result = 10 / 2

except ZeroDivisionError:
    print("Division by zero is not allowed.")

else:
    print(result)
```

## 17. The finally Block

The finally block executes whether an exception occurs or not.

Common use cases include:

- Closing files
- Releasing resources
- Cleaning up temporary data
- Completing final operations

### Complete Exception Handling Structure

```python
try:
    # Execute potentially risky code.

    pass

except Exception:
    # Handle an exception.

    pass

else:
    # Execute when no exception occurs.

    pass

finally:
    # Execute regardless of the outcome.

    pass
```

## 18. Accessing Exception Objects

The as keyword allows access to the exception object.

```python
try:
    number = int("Python")

except ValueError as error:
    print(error)
```

The exception object can provide information about the error generated by Python.

## 19. Raising Exceptions

The raise statement allows programmers to manually raise exceptions when an invalid situation is detected.

It is commonly used for input validation.

```python
def check_age(age):

    if age < 0 or age > 130:
        raise ValueError("Age must be between 0 and 130.")

    return "Adult" if age >= 18 else "Minor"
```

The raised exception can be handled using try-except.

### Benefits of Raising Exceptions

- Prevents invalid operations.
- Enforces validation rules.
- Communicates errors clearly.
- Improves program reliability.

The selected exception type should accurately describe the invalid situation.

## Key Takeaways

- Python includes a powerful Standard Library.
- The math module provides mathematical functions and constants.
- The random module supports random selection and simulations.
- The time module provides timestamps and execution delays.
- The datetime module simplifies date and time operations.
- timedelta represents time intervals.
- strftime() formats date and time information.
- strptime() converts formatted strings into datetime objects.
- try and except provide controlled exception handling.
- Multiple except blocks handle different error types.
- else executes when no exception occurs.
- finally executes regardless of the outcome.
- raise allows programmers to signal invalid situations explicitly.
