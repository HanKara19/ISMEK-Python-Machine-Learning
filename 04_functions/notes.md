# Module 04 - Functions

## 1. Introduction to Functions

Functions are named, reusable blocks of code designed to perform specific tasks.

They help organize repetitive calculations, data transformations and other operations into reusable components.

### DRY Principle (Don't Repeat Yourself)

If you repeatedly copy and paste the same code, you probably need to create a function.

Functions improve:

- Code readability
- Code reusability
- Maintainability
- Modularity
- Problem-solving efficiency

## 2. Function Syntax

```python
def function_name(parameter1, parameter2):
    """Docstring describing the purpose of the function."""
    # Function body
    return result
```

- `def`: Defines a function.
- Function name: Identifies the function.
- Parameter: A placeholder variable in the function definition.
- Argument: The actual value passed to a function.
- Docstring: Describes what the function does.
- Return: Sends a result back to the caller and terminates the function.

A function must be called to execute its body.

## 3. Functions Without Parameters

Functions do not always require parameters.

```python
def greet():
    print("Hello")

greet()
```

The same function can be called multiple times without repeating its implementation.

## 4. Functions With Parameters

Parameters allow functions to receive external values.

```python
def greet(name):
    print("Hello " + name)

greet("Alice")
```

When a required argument is missing, Python raises a TypeError.

Passing an incompatible data type can also cause an error.

## 5. Functions With Multiple Parameters

A function can accept multiple parameters.

```python
def add(x, y):
    print(x + y)

add(3, 6)
```

Arguments are assigned to parameters according to their position unless keyword arguments are used.

## 6. Local Variables

Variables defined inside a function are called local variables.

They are normally accessible only within that function.

```python
def rectangle_area(width, height):
    area = width * height
    return area
```

In this example, area is a local variable.

## 7. Default Parameters

Default parameters allow functions to use predefined values when arguments are not provided.

```python
def greet(message, name="Angnim"):
    print(f"{message} {name}.")
```

Default values can be overridden by passing arguments explicitly.

Required parameters must appear before parameters with default values.

## 8. The Return Statement

The return statement transfers a result back to the caller and terminates the execution of the function.

Functions without an explicit return statement return None.

### Difference Between print and return

| print | return |
|-------|--------|
| Displays a value on the screen | Returns a value to the caller |
| Used for displaying information | Used for producing reusable results |
| Does not return the displayed value | Allows the result to be stored |
| Does not terminate the function | Terminates the function |

Example:

```python
def calculate_average(x, y):
    return (x + y) / 2

result = calculate_average(3, 7)
print(result)
```

The returned result can be stored, printed or used in another calculation.

## 9. Returning Multiple Values

Python functions can return multiple values.

These values are automatically packed into a tuple.

```python
def split_full_name(full_name):
    first_name = full_name.split()[0]
    last_name = full_name.split()[1]

    return first_name, last_name
```

The returned values can also be unpacked into separate variables.

```python
first_name, last_name = split_full_name("John Smith")
```

## 10. Positional and Keyword Arguments

Arguments can be passed to functions in two main ways.

### Positional Arguments

Arguments are matched with parameters according to their order.

```python
greet("Alice", "London")
```

### Keyword Arguments

Arguments are assigned using their parameter names.

```python
greet(city="London", name="Alice")
```

When keyword arguments are used, their order does not matter.

## 11. Variable-Length Positional Arguments (*args)

The *args syntax allows a function to accept a variable number of positional arguments.

The single asterisk (*) collects positional arguments into a tuple.

```python
def calculate_average(*numbers):
    if not numbers:
        return 0

    return sum(numbers) / len(numbers)
```

The name args is only a convention. Other names, such as numbers, can also be used.

Inside the function, these arguments can be:

- Iterated over using loops
- Accessed by index
- Processed using sum()
- Counted using len()

## 12. Variable-Length Keyword Arguments (**kwargs)

The **kwargs syntax allows a function to accept a variable number of keyword arguments.

The double asterisk (**) collects keyword arguments into a dictionary.

```python
def create_profile(username, **details):
    print(username)

    for key, value in details.items():
        print(key, value)
```

The name kwargs is a convention.

Inside the function, keyword arguments can be accessed using standard dictionary operations.

Examples:

- items()
- get()
- Dictionary key access

### Difference Between args and kwargs

| Feature | *args | **kwargs |
|---------|-------|----------|
| Argument type | Positional | Keyword |
| Data structure | Tuple | Dictionary |
| Operator | Single asterisk | Double asterisk |
| Example | function(1, 2, 3) | function(name="Alice", age=25) |

## 13. Lambda Functions

Lambda functions are short, anonymous functions containing a single expression.

They are commonly used for simple operations, sorting, transformation and filtering.

### Syntax

```python
lambda parameter1, parameter2: expression
```

Lambda functions automatically return the result of their expression.

They do not require the return keyword.

Unlike regular functions, lambda functions cannot contain multiple statements.

For complex operations, regular functions defined with def are generally more readable.

### Single-Parameter Lambda

```python
square = lambda x: x ** 2
```

### Multiple-Parameter Lambda

```python
add = lambda a, b: a + b
```

### Conditional Lambda

```python
label = lambda score: "Passed" if score >= 60 else "Failed"
```

## 14. Using Lambda With sorted()

The sorted() function returns a new sorted list.

The key parameter specifies the value used for sorting.

```python
students = [
    ("Zeynep", 88),
    ("Ahmet", 64),
    ("Mehmet", 95),
    ("Elif", 76)
]

sorted_students = sorted(students, key=lambda record: record[1])
```

The expression record[1] selects the student's score.

To sort in descending order, use reverse=True.

## 15. Using Lambda With map()

The map() function applies the same transformation to every element of an iterable.

```python
prices = [100, 250, 400, 80]

prices_with_vat = list(
    map(lambda price: round(price * 1.18, 2), prices)
)
```

In this example, an illustrative 18% VAT rate is added to every price.

The list() function converts the map iterator into a list.

## 16. Using Lambda With filter()

The filter() function selects elements that satisfy a specified condition.

Only elements for which the function returns True are retained.

```python
numbers = [12, 5, 28, 3, 45, 18, 7]

filtered_numbers = list(
    filter(lambda number: number > 15 and number % 2 == 0, numbers)
)
```

This example selects even numbers greater than 15.

### sorted(), map() and filter() Comparison

| Function | Purpose |
|----------|---------|
| sorted() | Sorts elements |
| map() | Transforms elements |
| filter() | Selects elements based on a condition |

## 17. Function Exercises

### Exercise 1 - Even Number Checker (Easy)

Create a function named is_even(number).

The function must return True if the number is even and False otherwise.

### Exercise 2 - Prime Number Checker (Easy-Intermediate)

Convert the prime number checker from Module 03 into a reusable function named is_prime(number).

Use the function to list all prime numbers between 1 and 50.

### Exercise 3 - Finding the Largest Number (Intermediate)

Create a function named find_largest(*numbers).

Requirements:

- Accept any number of positional arguments.
- Return the largest number.
- Do not use the built-in max() function.
- Return None if no arguments are provided.

### Exercise 4 - Employee Salary Filtering and Sorting (Hard)

Create a function that accepts a list of employee dictionaries.

Each dictionary contains an employee's name and salary.

Requirements:

- Filter employees whose salaries are greater than a specified threshold.
- Sort the remaining employees by salary in descending order.
- Use lambda functions with filter() and sorted().
- Use a default threshold of zero.

## 18. Mini Project - Functional Calculator

### Scenario

Develop a menu-driven calculator that organizes mathematical operations into separate functions and records calculation history.

### Supported Operations

- Addition
- Subtraction
- Multiplication
- Division
- Exponentiation

### Requirements

- Implement each mathematical operation as a separate function.
- Store operation symbols and function references in a dictionary.
- Display an interactive menu.
- Accept numeric input from the user.
- Prevent division by zero.
- Handle invalid input.
- Store successful calculations in a history list.
- Allow users to display calculation history.
- Continue running until the user selects the exit option.

### First-Class Functions

Python functions are first-class objects.

They can be:

- Assigned to variables
- Stored inside dictionaries
- Passed to other functions
- Called dynamically

Example:

```python
OPERATIONS = {
    "1": ("+", add),
    "2": ("-", subtract)
}
```

### Main Function

The main() function manages the program's execution flow.

```python
if __name__ == "__main__":
    main()
```

This condition ensures that main() is executed when the Python file is run directly, but not when it is imported as a module.

### Concepts Used

- Functions
- Dictionaries
- Lists
- While loops
- Conditional statements
- Return values
- Tuple unpacking
- Formatted strings
- Exception handling
- Modular programming

The complete implementation is available in:

`../mini_projects/functional_calculator.py`

## Key Takeaways

- Functions make code reusable and modular.
- Parameters receive values passed to functions.
- The return statement produces reusable results.
- Default parameters make functions more flexible.
- *args collects positional arguments into a tuple.
- **kwargs collects keyword arguments into a dictionary.
- Lambda functions provide short, single-expression operations.
- sorted(), map() and filter() simplify data processing.
- Functions can be stored and called dynamically.
- Modular programming improves code organization.
